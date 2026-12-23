# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.video import extract_audio

# Create a fresh directory
pxt.drop_dir('audio_extract_demo', force=True)
pxt.create_dir('audio_extract_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for videos
videos = pxt.create_table(
    'audio_extract_demo/videos', {'title': pxt.String, 'video': pxt.Video}
)


# %%NBQA-CELL-SEPe2a9c4
# Add computed column to extract audio as MP3
videos.add_computed_column(
    audio=extract_audio(videos.video, format='mp3')
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a sample video (from multimedia-commons with audio)
video_url = 's3://multimedia-commons/data/videos/mp4/ffe/ffb/ffeffbef41bbc269810b2a1a888de.mp4'

videos.insert([{'title': 'Sample Video', 'video': video_url}])


# %%NBQA-CELL-SEPe2a9c4
# View results
videos.select(videos.title, videos.audio).collect()


# %%NBQA-CELL-SEPe2a9c4
# Install whisper for transcription
hash(0xCD7CD6FE)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import whisper

# Add transcription of the extracted audio
videos.add_computed_column(
    transcription=whisper.transcribe(videos.audio, model='base.en')
)


# %%NBQA-CELL-SEPe2a9c4
# Extract the transcript text
videos.add_computed_column(transcript=videos.transcription.text)


# %%NBQA-CELL-SEPe2a9c4
# View the full pipeline results
videos.select(videos.title, videos.transcript).collect()
