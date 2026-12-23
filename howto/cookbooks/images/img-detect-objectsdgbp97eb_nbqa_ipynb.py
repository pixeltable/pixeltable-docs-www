# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.yolox import yolox

# Create a fresh directory
pxt.drop_dir('detection_demo', force=True)
pxt.create_dir('detection_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for images
images = pxt.create_table('detection_demo/images', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
# Insert sample images (COCO dataset samples with common objects)
image_urls = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000090.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000106.jpg',
]

images.insert([{'image': url} for url in image_urls])


# %%NBQA-CELL-SEPe2a9c4
# View images
images.collect()


# %%NBQA-CELL-SEPe2a9c4
# Run YOLOX object detection
# model_id options: yolox_nano, yolox_tiny, yolox_s, yolox_m, yolox_l, yolox_x
images.add_computed_column(
    detections=yolox(images.image, model_id='yolox_m', threshold=0.5)
)


# %%NBQA-CELL-SEPe2a9c4
# View detection results
images.select(images.image, images.detections).collect()


# %%NBQA-CELL-SEPe2a9c4
# Extract number of detections
@pxt.udf
def count_objects(detections: dict) -> int:
    """Count the number of detected objects."""
    return len(detections.get('labels', []))


images.add_computed_column(object_count=count_objects(images.detections))


# %%NBQA-CELL-SEPe2a9c4
# Extract unique object classes
@pxt.udf
def get_classes(detections: dict) -> list:
    """Get list of detected object classes."""
    return list(set(detections.get('labels', [])))


images.add_computed_column(object_classes=get_classes(images.detections))


# %%NBQA-CELL-SEPe2a9c4
# View summary
images.select(
    images.image, images.object_count, images.object_classes
).collect()
