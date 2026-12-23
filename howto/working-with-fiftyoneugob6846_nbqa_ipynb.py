# %%NBQA-CELL-SEPe2a9c4
import fiftyone as fo
import pixeltable as pxt

# Create a Pixeltable directory for the demo. We first drop the directory if it
# exists, in order to ensure a clean environment.

pxt.drop_dir('fo_demo', force=True)
pxt.create_dir('fo_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create a Pixeltable table for our dataset and insert some sample images.

url_prefix = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images'

urls = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000019.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000025.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000030.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000034.jpg',
]

t = pxt.create_table('fo_demo/images', {'image': pxt.Image})
t.insert({'image': url} for url in urls)
t.head()


# %%NBQA-CELL-SEPe2a9c4
fo_dataset = pxt.io.export_images_as_fo_dataset(t, t.image)
session = fo.launch_app(fo_dataset)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import (
    detr_for_object_detection,
    vit_for_image_classification,
)

t.add_computed_column(
    classifications=vit_for_image_classification(
        t.image, model_id='google/vit-base-patch16-224'
    )
)
t.add_computed_column(
    detections=detr_for_object_detection(
        t.image, model_id='facebook/detr-resnet-50'
    )
)


# %%NBQA-CELL-SEPe2a9c4
t.head()


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def vit_to_fo(vit_labels: list) -> list:
    return [
        {'label': label, 'confidence': score}
        for label, score in zip(
            vit_labels['label_text'], vit_labels['scores']
        )
    ]


@pxt.udf
def detr_to_fo(img: pxt.Image, detr_labels: dict) -> list:
    result = []
    for label, box, score in zip(
        detr_labels['label_text'],
        detr_labels['boxes'],
        detr_labels['scores'],
    ):
        # DETR gives us bounding boxes in (x1,y1,x2,y2) absolute (pixel) coordinates.
        # Voxel51 expects (x,y,w,h) relative (fractional) coordinates.
        # So we need to do a conversion.
        fo_box = [
            box[0] / img.width,
            box[1] / img.height,
            (box[2] - box[0]) / img.width,
            (box[3] - box[1]) / img.height,
        ]
        result.append(
            {'label': label, 'bounding_box': fo_box, 'confidence': score}
        )
    return result


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.image,
    t.classifications,
    vit_to_fo(t.classifications),
    t.detections,
    detr_to_fo(t.image, t.detections),
).head()


# %%NBQA-CELL-SEPe2a9c4
fo_dataset = pxt.io.export_images_as_fo_dataset(
    t,
    t.image,
    classifications=vit_to_fo(t.classifications),
    detections=detr_to_fo(t.image, t.detections),
)
session = fo.launch_app(fo_dataset)


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    detections_101=detr_for_object_detection(
        t.image, model_id='facebook/detr-resnet-101'
    )
)


# %%NBQA-CELL-SEPe2a9c4
fo_dataset = pxt.io.export_images_as_fo_dataset(
    t,
    t.image,
    classifications=vit_to_fo(t.classifications),
    detections={
        'detections_50': detr_to_fo(t.image, t.detections),
        'detections_101': detr_to_fo(t.image, t.detections_101),
    },
)
session = fo.launch_app(fo_dataset)
