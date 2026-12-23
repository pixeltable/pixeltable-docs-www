# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.vision import bboxes_draw
from pixeltable.functions.yolox import yolox

# Create a fresh directory
pxt.drop_dir('viz_demo', force=True)
pxt.create_dir('viz_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for images
images = pxt.create_table('viz_demo/images', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
# Step 1: Run object detection
images.add_computed_column(
    detections=yolox(images.image, model_id='yolox_m', threshold=0.5)
)


# %%NBQA-CELL-SEPe2a9c4
# Step 2: Draw bounding boxes on the image
# Note: bboxes_draw takes image, boxes, and labels (scores are not used for drawing)
images.add_computed_column(
    annotated=bboxes_draw(
        images.image,
        images.detections.bboxes,
        labels=images.detections.labels,
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert sample images
base_url = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images'

image_urls = [
    f'{base_url}/000000000036.jpg',  # cats
    f'{base_url}/000000000139.jpg',  # elephants
]

images.insert([{'image': url} for url in image_urls])


# %%NBQA-CELL-SEPe2a9c4
# View original vs annotated images side by side
images.select(images.image, images.annotated).collect()


# %%NBQA-CELL-SEPe2a9c4
# View detection details
images.select(images.detections).collect()
