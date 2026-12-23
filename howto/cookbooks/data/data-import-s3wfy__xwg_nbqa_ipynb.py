# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Create a fresh directory
pxt.drop_dir('cloud_demo', force=True)
pxt.create_dir('cloud_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create a table with image column
images = pxt.create_table('cloud_demo/images', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
# Insert images by URL (HTTP)
image_urls = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000090.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000106.jpg',
]

images.insert([{'image': url} for url in image_urls])


# %%NBQA-CELL-SEPe2a9c4
# View images - files are downloaded and cached on access
images.collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table with video column
videos = pxt.create_table('cloud_demo/videos', {'video': pxt.Video})


# %%NBQA-CELL-SEPe2a9c4
# Insert videos by S3 URL (public bucket, no credentials needed)
s3_prefix = 's3://multimedia-commons/'
video_paths = [
    'data/videos/mp4/ffe/ffb/ffeffbef41bbc269810b2a1a888de.mp4',
    'data/videos/mp4/ffe/feb/ffefebb41485539f964760e6115fbc44.mp4',
]

videos.insert([{'video': s3_prefix + path} for path in video_paths])


# %%NBQA-CELL-SEPe2a9c4
# View videos - downloaded and cached on access
videos.collect()


# %%NBQA-CELL-SEPe2a9c4
# Add computed columns for image properties
images.add_computed_column(width=images.image.width)
images.add_computed_column(height=images.image.height)


# %%NBQA-CELL-SEPe2a9c4
# View with computed properties
images.select(images.image, images.width, images.height).collect()


# %%NBQA-CELL-SEPe2a9c4
import pixeltable.functions as pxtf

# Generate presigned URLs for videos (1-hour expiration)
videos.select(
    videos.video,
    original_uri=videos.video.fileurl,
    http_url=pxtf.net.presigned_url(videos.video.fileurl, 3600),
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Store presigned URLs as computed column for API responses
videos.add_computed_column(
    serving_url=pxtf.net.presigned_url(
        videos.video.fileurl, 86400
    )  # 24-hour expiration
)
