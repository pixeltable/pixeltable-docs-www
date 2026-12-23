# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import openai, whisper

# Create a fresh directory
pxt.drop_dir('podcast_demo', force=True)
pxt.create_dir('podcast_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for audio files
podcasts = pxt.create_table(
    'podcast_demo/episodes', {'title': pxt.String, 'audio': pxt.Audio}
)


# %%NBQA-CELL-SEPe2a9c4
# Step 1: Transcribe with local Whisper (uses GPU if available)
podcasts.add_computed_column(
    transcription=whisper.transcribe(podcasts.audio, model='base.en')
)


# %%NBQA-CELL-SEPe2a9c4
# Extract the text from the transcription result
podcasts.add_computed_column(transcript_text=podcasts.transcription.text)


# %%NBQA-CELL-SEPe2a9c4
# Step 2: Summarize the transcript with OpenAI
summary_prompt = (
    """Summarize this transcript in 2-3 sentences, then list 3 key points.

Transcript:
"""
    + podcasts.transcript_text
)

podcasts.add_computed_column(
    summary_response=openai.chat_completions(
        messages=[{'role': 'user', 'content': summary_prompt}],
        model='gpt-4o-mini',
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Extract summary text from response
podcasts.add_computed_column(
    summary=podcasts.summary_response.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Insert sample audio
audio_url = 'https://github.com/pixeltable/pixeltable/raw/main/docs/resources/10-minute%20tour%20of%20Pixeltable.mp3'

podcasts.insert([{'title': 'Pixeltable Tour', 'audio': audio_url}])


# %%NBQA-CELL-SEPe2a9c4
# View transcript
podcasts.select(podcasts.title, podcasts.transcript_text).collect()


# %%NBQA-CELL-SEPe2a9c4
# View summary
podcasts.select(podcasts.title, podcasts.summary).collect()
