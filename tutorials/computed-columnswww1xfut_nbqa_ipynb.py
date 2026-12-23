# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.create_dir('fundamentals', if_exists='ignore')
pop_t = pxt.create_table(
    'fundamentals/population',
    source='https://github.com/pixeltable/pixeltable/raw/release/docs/resources/world-population-data.csv',
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
pop_t.head(5)


# %%NBQA-CELL-SEPe2a9c4
pop_t


# %%NBQA-CELL-SEPe2a9c4
pop_t.select(
    pop_t.country, yoy_change=(pop_t.pop_2023 - pop_t.pop_2022)
).head(5)


# %%NBQA-CELL-SEPe2a9c4
pop_t.add_computed_column(yoy_change=(pop_t.pop_2023 - pop_t.pop_2022))


# %%NBQA-CELL-SEPe2a9c4
pop_t


# %%NBQA-CELL-SEPe2a9c4
pop_t.select(pop_t.country, pop_t.yoy_change).head(5)


# %%NBQA-CELL-SEPe2a9c4
pop_t.add_computed_column(
    yoy_percent_change=(100 * pop_t.yoy_change / pop_t.pop_2022)
)


# %%NBQA-CELL-SEPe2a9c4
pop_t


# %%NBQA-CELL-SEPe2a9c4
pop_t.select(
    pop_t.country, pop_t.yoy_change, pop_t.yoy_percent_change
).head(5)


# %%NBQA-CELL-SEPe2a9c4
pop_t.insert(country='California', pop_2023=39110000, pop_2022=39030000)


# %%NBQA-CELL-SEPe2a9c4
pop_t.tail(5)


# %%NBQA-CELL-SEPe2a9c4
pop_t.recompute_columns(pop_t.yoy_change, pop_t.yoy_percent_change)


# %%NBQA-CELL-SEPe2a9c4
pop_t.tail(5)


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('fundamentals/image_ops', {'source': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
url_prefix = 'https://github.com/pixeltable/pixeltable/raw/release/docs/resources/images'
images = ['000000000139.jpg', '000000000632.jpg', '000000000872.jpg']
t.insert({'source': f'{url_prefix}/{image}'} for image in images)


# %%NBQA-CELL-SEPe2a9c4
t.collect()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(metadata=t.source.get_metadata())
t.collect()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(rotated=t.source.rotate(10))


# %%NBQA-CELL-SEPe2a9c4
t.collect()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    rotated_transparent=t.source.convert('RGBA').rotate(10)
)
t.collect()


# %%NBQA-CELL-SEPe2a9c4
t


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import detr_for_object_detection

t.add_computed_column(
    detections=detr_for_object_detection(
        t.source, model_id='facebook/detr-resnet-50', threshold=0.8
    )
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.source, t.detections).collect()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.vision import bboxes_draw

t.add_computed_column(
    image_with_bb=bboxes_draw(
        t.source,
        t.detections.boxes,
        labels=t.detections.label_text,
        fill=True,
    )
)
t.select(t.source, t.image_with_bb).collect()


# %%NBQA-CELL-SEPe2a9c4
t.select(t.image_with_bb).head(1)


# %%NBQA-CELL-SEPe2a9c4
t


# %%NBQA-CELL-SEPe2a9c4
more_images = ['000000000108.jpg', '000000000885.jpg']
t.insert({'source': f'{url_prefix}/{image}'} for image in more_images)


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.source, t.image_with_bb, t.detections.label_text, t.metadata
).tail(2)
