# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
import pixeltable.functions as pxtf

pxt.drop_dir('podcast_demo', force=True, if_not_exists='ignore')
pxt.create_dir('podcast_demo')


# %%NBQA-CELL-SEPe2a9c4
episodes = pxt.create_table(
    'podcast_demo/episodes', {'title': pxt.String, 'audio': pxt.Audio}
)


# %%NBQA-CELL-SEPe2a9c4
episodes.insert(
    [
        {
            'title': 'Lex Fridman Podcast Excerpt',
            'audio': 'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/audio-transcription-demo/Lex-Fridman-Podcast-430-Excerpt-0.mp4',
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
episodes.collect()


# %%NBQA-CELL-SEPe2a9c4
episodes


# %%NBQA-CELL-SEPe2a9c4
episodes.add_computed_column(
    transcription=pxtf.whisperx.transcribe(
        episodes.audio, model='tiny.en'
    )
)


# %%NBQA-CELL-SEPe2a9c4
episodes.select(
    first_segment=episodes.transcription.segments[0]
).collect()


# %%NBQA-CELL-SEPe2a9c4
episodes.select(
    segment_starts=episodes.transcription.segments['*'].start,
    segment_ends=episodes.transcription.segments['*'].end,
    segment_text=episodes.transcription.segments['*'].text,
).collect()


# %%NBQA-CELL-SEPe2a9c4
episodes.select(
    start=episodes.transcription.segments[0].start,
    end=episodes.transcription.segments[0].end,
    text=episodes.transcription.segments[0].text,
).collect()


# %%NBQA-CELL-SEPe2a9c4
segments = pxt.create_view(
    'podcast_demo/segments',
    episodes,
    iterator=pxtf.json.list_iterator(
        start=episodes.transcription.segments['*'].start.astype(
            pxt.Json[[float]]
        ),
        end=episodes.transcription.segments['*'].end.astype(
            pxt.Json[[float]]
        ),
        text=episodes.transcription.segments['*'].text.astype(
            pxt.Json[[str]]
        ),
    ),
)


# %%NBQA-CELL-SEPe2a9c4
segments


# %%NBQA-CELL-SEPe2a9c4
segments.select(segments.start, segments.end, segments.text).collect()


# %%NBQA-CELL-SEPe2a9c4
segments.add_computed_column(
    title_response=pxtf.openai.chat_completions(
        messages=[
            {
                'role': 'user',
                'content': pxtf.string.format(
                    'Write a short chapter title (5-10 words) for this podcast segment. '
                    'Return only the title, no quotes or extra punctuation.\n\n{0}',
                    segments.text,
                ),
            }
        ],
        model='gpt-4o-mini',
    ),
    if_exists='replace',
)

segments.add_computed_column(
    chapter_title=segments.title_response.choices[0].message.content,
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
segments.select(segments.text, segments.chapter_title).collect()


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def format_timestamp(start: float, chapter_title: str) -> str:
    mins, secs = divmod(int(start), 60)
    title = chapter_title.strip('"')
    return f'{mins}:{secs:02d} - {title}'


segments.add_computed_column(
    timestamp=format_timestamp(segments.start, segments.chapter_title),
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
segments.select(segments.timestamp).order_by(segments.start).collect()


# %%NBQA-CELL-SEPe2a9c4
print('\n'.join(segments.order_by(segments.start).collect()['timestamp']))


# %%NBQA-CELL-SEPe2a9c4
import os
import subprocess
import tempfile


@pxt.udf
def slice_audio(audio: pxt.Audio, start: float, end: float) -> pxt.Audio:
    """Extract a time range from an audio file using ffmpeg."""
    fd, output_path = tempfile.mkstemp(suffix='.mp4')
    os.close(fd)
    subprocess.run(
        [
            'ffmpeg',
            '-y',
            '-i',
            str(audio),
            '-ss',
            str(start),
            '-to',
            str(end),
            '-c',
            'copy',
            output_path,
        ],
        capture_output=True,
        check=True,
    )
    return output_path


segments.add_computed_column(
    audio_clip=slice_audio(segments.audio, segments.start, segments.end),
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
segments.select(segments.timestamp, segments.audio_clip).order_by(
    segments.start
).collect()
