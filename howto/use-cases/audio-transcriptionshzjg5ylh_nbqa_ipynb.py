# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.drop_dir(
    'transcription_demo', force=True
)  # Ensure a clean slate for the demo
pxt.create_dir('transcription_demo')

# Create a table to store our videos and workflow
video_table = pxt.create_table(
    'transcription_demo/video_table', {'video': pxt.Video}
)

video_table


# %%NBQA-CELL-SEPe2a9c4
videos = [
    'https://github.com/pixeltable/pixeltable/raw/release/docs/resources/audio-transcription-demo/'
    f'Lex-Fridman-Podcast-430-Excerpt-{n}.mp4'
    for n in range(3)
]

video_table.insert({'video': video} for video in videos[:2])
video_table.show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.video import extract_audio

video_table.add_computed_column(
    audio=extract_audio(video_table.video, format='mp3')
)
video_table.show()


# %%NBQA-CELL-SEPe2a9c4
video_table


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.audio import get_metadata

video_table.add_computed_column(metadata=get_metadata(video_table.audio))
video_table.show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import whisper

video_table.add_computed_column(
    transcription=whisper.transcribe(
        audio=video_table.audio, model='base.en'
    )
)

video_table.select(
    video_table.video, video_table.transcription.text
).show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.string import string_splitter

sentences_view = pxt.create_view(
    'transcription_demo/sentences_view',
    video_table,
    iterator=string_splitter(
        video_table.transcription.text, separators='sentence'
    ),
)


# %%NBQA-CELL-SEPe2a9c4
sentences_view.select(sentences_view.pos, sentences_view.text).show(8)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sentence_transformer

sentences_view.add_embedding_index(
    'text',
    embedding=sentence_transformer.using(model_id='intfloat/e5-large-v2'),
)


# %%NBQA-CELL-SEPe2a9c4
sim = sentences_view.text.similarity(string='What is happiness?')

(
    sentences_view.order_by(sim, asc=False)
    .limit(10)
    .select(sentences_view.text, similarity=sim)
    .collect()
)


# %%NBQA-CELL-SEPe2a9c4
video_table.insert([{'video': videos[2]}])


# %%NBQA-CELL-SEPe2a9c4
video_table.select(
    video_table.video,
    video_table.metadata,
    video_table.transcription.text,
).show()


# %%NBQA-CELL-SEPe2a9c4
sim = sentences_view.text.similarity(string='What is happiness?')

(
    sentences_view.order_by(sim, asc=False)
    .limit(20)
    .select(sentences_view.text, similarity=sim)
    .collect()
)


# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key:')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import openai

video_table.add_computed_column(
    transcription_from_api=openai.transcriptions(
        video_table.audio, model='whisper-1'
    )
)


# %%NBQA-CELL-SEPe2a9c4
video_table.select(
    video_table.video,
    video_table.transcription.text,
    video_table.transcription_from_api.text,
).show()


# %%NBQA-CELL-SEPe2a9c4
video_table.select(
    video_table.transcription, video_table.transcription_from_api
).show(1)
