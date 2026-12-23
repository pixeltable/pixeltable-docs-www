# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pathlib import Path

# Clean slate for this demo
pxt.drop_dir('blob_storage_demo', force=True)
pxt.create_dir('blob_storage_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table
t = pxt.create_table(
    'blob_storage_demo/media',
    {'source_image': pxt.Image},
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
t


# %%NBQA-CELL-SEPe2a9c4
sample_image = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg'
t.insert(source_image=sample_image)


# %%NBQA-CELL-SEPe2a9c4
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Let's see where the source_image is stored by default
t.select(t.source_image.fileurl).collect()


# %%NBQA-CELL-SEPe2a9c4
# Add computed column with no destination specified - uses default
t.add_computed_column(
    flipped=t.source_image.transpose(0), if_exists='replace'
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.flipped, t.flipped.fileurl).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a local destination directory
# For S3: dest_rotated = "s3://my-bucket/rotated/"
# For GCS: dest_rotated = "gs://my-bucket/rotated/"
base_path = Path.home() / 'Desktop' / 'pixeltable_outputs'
base_path.mkdir(parents=True, exist_ok=True)

dest_rotated = str(base_path / 'rotated')

# Create directory (only needed for local paths)
Path(dest_rotated).mkdir(exist_ok=True)


# %%NBQA-CELL-SEPe2a9c4
# Add column WITH explicit destination
t.add_computed_column(
    rotated=t.source_image.rotate(90),
    destination=dest_rotated,
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.rotated, t.rotated.fileurl).collect()


# %%NBQA-CELL-SEPe2a9c4
t.select(t.flipped, t.flipped.fileurl).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a different destination for thumbnails
dest_thumbnails = str(base_path / 'thumbnails')
Path(dest_thumbnails).mkdir(exist_ok=True)

# Add column with explicit destination (overrides any global default)
t.add_computed_column(
    thumbnail=t.source_image.thumbnail((128, 128)),
    destination=dest_thumbnails,
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.thumbnail, t.thumbnail.fileurl).collect()


# %%NBQA-CELL-SEPe2a9c4
t.select(
    source=t.source_image.fileurl,
    rotated=t.rotated.fileurl,
    flipped=t.flipped.fileurl,
).collect()


# %%NBQA-CELL-SEPe2a9c4
import os

# Use HTTPS URL format for Backblaze B2
b2_region = 'us-east-005'
b2_bucket = 'pixeltable'
cloud_destination = (
    f'https://s3.{b2_region}.backblazeb2.com/{b2_bucket}/presigned-demo/'
)

# Add the computed column
t.add_computed_column(
    cloud_thumbnail=t.source_image.thumbnail((64, 64)),
    destination=cloud_destination,
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
# Now generate presigned URLs for the cloud-stored files
from pixeltable.functions import net

t.select(
    cloud_thumbnail=t.cloud_thumbnail,
    storage_url=t.cloud_thumbnail.fileurl,
    presigned_url=net.presigned_url(
        t.cloud_thumbnail.fileurl, 3600
    ),  # 1-hour expiration
).collect()
