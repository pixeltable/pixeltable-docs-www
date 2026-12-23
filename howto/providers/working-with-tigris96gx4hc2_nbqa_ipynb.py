# %%NBQA-CELL-SEPe2a9c4
import os
from getpass import getpass

os.environ['AWS_ACCESS_KEY_ID'] = getpass('Tigris access key ID')
os.environ['AWS_SECRET_ACCESS_KEY'] = getpass('Tigris secret access key')
bucket_name = getpass('Tigris bucket name')

os.environ['PIXELTABLE_INPUT_MEDIA_DEST'] = (
    f'https://t3.storage.dev/{bucket_name}/input/'
)
os.environ['PIXELTABLE_OUTPUT_MEDIA_DEST'] = (
    f'https://t3.storage.dev/{bucket_name}/output/'
)


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from datasets import load_dataset

# Create directory for this demo
pxt.drop_dir('tigris', force=True)
pxt.create_dir('tigris', if_exists='replace')


# Load the dataset
ds = load_dataset('XeIaso/botw-screenshots-captioned')
# Import it to pixeltable with the name screenshots
pxt.drop_table('tigris/screenshots', force=True)
screenshots = pxt.create_table(
    'tigris/screenshots', source=ds, if_exists='replace'
)


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column for thumbnails
# Uses output_media_dest by default, or specify a custom destination
screenshots.add_computed_column(
    thumbnail=screenshots.image.resize((256, 256)),
    destination=f'https://t3.storage.dev/{bucket_name}/botw-screenshots/thumbnails/',
)


# %%NBQA-CELL-SEPe2a9c4
results = screenshots.limit(1).collect()
results


# %%NBQA-CELL-SEPe2a9c4
screenshots.select(
    image=screenshots.image,
    image_url=screenshots.image.fileurl,
    thumbnail=screenshots.thumbnail,
    thumbnail_url=screenshots.thumbnail.fileurl,
).limit(1).collect()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import net

# Generate presigned URLs with 1-hour expiration (3600 seconds)
screenshots.select(
    image=screenshots.image,
    image_url=screenshots.image.fileurl,
    image_presigned=net.presigned_url(screenshots.image.fileurl, 3600),
    thumbnail=screenshots.thumbnail,
    thumbnail_url=screenshots.thumbnail.fileurl,
    thumbnail_presigned=net.presigned_url(
        screenshots.thumbnail.fileurl, 3600
    ),
).limit(1).collect()
