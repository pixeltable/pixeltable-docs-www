# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.video import frame_iterator

# Create a fresh directory
pxt.drop_dir('video_demo', force=True)
pxt.create_dir('video_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for videos
videos = pxt.create_table('video_demo/videos', {'video': pxt.Video})


# %%NBQA-CELL-SEPe2a9c4
# Insert a sample video
videos.insert(
    [
        {
            'video': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/bangkok.mp4'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Extract 1 frame per second
frames = pxt.create_view(
    'video_demo/frames',
    videos,
    iterator=frame_iterator(
        videos.video,
        fps=1.0,  # 1 frame per second
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# View extracted frames
frames.select(frames.frame, frames.pos).head(3)


# %%NBQA-CELL-SEPe2a9c4
# Extract only keyframes (much faster for long videos)
keyframes = pxt.create_view(
    'video_demo/keyframes',
    videos,
    iterator=frame_iterator(videos.video, keyframes_only=True),
)
keyframes.select(keyframes.frame).head(3)
