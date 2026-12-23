# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
import pixeltable.functions as pxtf

# Create a fresh directory
pxt.drop_dir('thumbnail_demo', force=True)
pxt.create_dir('thumbnail_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for videos
videos = pxt.create_table('thumbnail_demo/videos', {'video': pxt.Video})


# %%NBQA-CELL-SEPe2a9c4
# Insert sample videos from public S3 bucket
s3_prefix = 's3://multimedia-commons/'
video_paths = [
    'data/videos/mp4/ffe/ffb/ffeffbef41bbc269810b2a1a888de.mp4',
    'data/videos/mp4/ffe/feb/ffefebb41485539f964760e6115fbc44.mp4',
]

videos.insert([{'video': s3_prefix + path} for path in video_paths])


# %%NBQA-CELL-SEPe2a9c4
# View videos
videos.collect()


# %%NBQA-CELL-SEPe2a9c4
# Extract frame at 1 second as thumbnail
videos.add_computed_column(
    thumbnail=pxtf.video.extract_frame(videos.video, timestamp=1.0)
)


# %%NBQA-CELL-SEPe2a9c4
# View thumbnails
videos.select(videos.video, videos.thumbnail).collect()


# %%NBQA-CELL-SEPe2a9c4
# Resize thumbnail to 320x180 (16:9 aspect ratio)
videos.add_computed_column(
    thumbnail_small=videos.thumbnail.resize((320, 180))
)


# %%NBQA-CELL-SEPe2a9c4
# View resized thumbnails with dimensions
videos.select(
    videos.thumbnail_small,
    videos.thumbnail_small.width,
    videos.thumbnail_small.height,
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a view with frames extracted at 0.5 fps (one frame every 2 seconds)
frames = pxt.create_view(
    'thumbnail_demo/frames',
    videos,
    iterator=pxtf.video.frame_iterator(videos.video, fps=0.5),
)


# %%NBQA-CELL-SEPe2a9c4
# View extracted frames (multiple per video)
frames.select(frames.frame, frames.pos).head(10)
