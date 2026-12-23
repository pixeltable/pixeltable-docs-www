# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import whisper
from pixeltable.functions.audio import audio_splitter

# Create a fresh directory
pxt.drop_dir('audio_demo', force=True)
pxt.create_dir('audio_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for audio files
audio = pxt.create_table('audio_demo/files', {'audio': pxt.Audio})


# %%NBQA-CELL-SEPe2a9c4
# Insert a sample audio file (video files also work - audio is extracted automatically)
audio.insert(
    [
        {
            'audio': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/audio-transcription-demo/Lex-Fridman-Podcast-430-Excerpt-0.mp4'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Split audio into segments for transcription
segments = pxt.create_view(
    'audio_demo/segments',
    audio,
    iterator=audio_splitter(
        audio.audio,
        duration=30.0,  # 30-second segments
        overlap=2.0,  # 2-second overlap for context
        min_segment_duration=5.0,  # Drop segments shorter than 5 seconds
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# View the segments
segments.select(segments.segment_start, segments.segment_end).collect()


# %%NBQA-CELL-SEPe2a9c4
# Add transcription column (runs locally - no API key needed)
segments.add_computed_column(
    transcription=whisper.transcribe(
        audio=segments.audio_segment,
        model='base.en',  # Options: tiny.en, base.en, small.en, medium.en, large
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Extract just the text
segments.add_computed_column(text=segments.transcription.text)


# %%NBQA-CELL-SEPe2a9c4
# View transcriptions with timestamps
segments.select(
    segments.segment_start, segments.segment_end, segments.text
).collect()
