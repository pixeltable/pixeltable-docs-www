# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.huggingface import (
    sam3_for_segmentation,
    sam_automatic_mask_generation,
)
from pixeltable.functions.vision import bboxes_draw, overlay_segmentation

pxt.drop_dir('sam3_demo', force=True)
pxt.create_dir('sam3_demo')

base_url = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images'

images = pxt.create_table(
    'sam3_demo/images', {'name': pxt.String, 'image': pxt.Image}
)
images.insert(
    [
        {'name': 'zebra', 'image': f'{base_url}/000000000034.jpg'},
        {'name': 'bento', 'image': f'{base_url}/000000000009.jpg'},
        {'name': 'boneyard', 'image': f'{base_url}/amarg-boneyard.jpg'},
        {'name': 'chest_xray', 'image': f'{base_url}/chest-xray.jpg'},
        {'name': 'solar_farm', 'image': f'{base_url}/solar-farm.jpg'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
images.select(
    images.image,
    segmented=overlay_segmentation(
        images.image,
        sam3_for_segmentation(images.image, text='zebra').masks,
        draw_contours=True,
    ),
).where(images.name == 'zebra').collect()


# %%NBQA-CELL-SEPe2a9c4
images.select(
    segmented=overlay_segmentation(
        images.image,
        sam_automatic_mask_generation(images.image).masks,
        draw_contours=True,
    )
).where(images.name == 'bento').collect()


# %%NBQA-CELL-SEPe2a9c4
images.select(
    images.image,
    segmented=overlay_segmentation(
        images.image,
        sam3_for_segmentation(
            images.image, input_boxes=[[10, 30, 470, 300]]
        ).masks,
        draw_contours=True,
    ),
).where(images.name == 'zebra').collect()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sam3_for_video_segmentation
from pixeltable.functions.video import clip, make_video

pxt.drop_dir('sam3_video', force=True)
pxt.create_dir('sam3_video')

bangkok = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/bangkok.mp4'

videos = pxt.create_table('sam3_video/videos', {'video': pxt.Video})
videos.add_computed_column(
    clipped_video=clip(videos.video, start_time=0, end_time=2)
)
videos.insert([{'video': bangkok}])

frames = pxt.create_view(
    'sam3_video/frames',
    videos,
    iterator=sam3_for_video_segmentation(
        videos.clipped_video, text=['car', 'motorcycle'], fps=5
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# bangkok.mp4 plays at 5 fps; rebuild at the same rate to keep the tempo.
# Note: You can improve the final frame's quality by padding the end then trimming it off
# this is because SAMv3 looks ahead a few frames for object tracking
frames.group_by(videos).select(
    segmented_video=make_video(
        frames.pos,
        bboxes_draw(
            img=overlay_segmentation(
                frames.frame, frames.masks, draw_contours=True
            ),
            boxes=frames.boxes.to_list(),
            labels=frames.labels.to_list(),
        ),
        fps=5,
    )
).collect()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.image import stitch_tiles, tile_iterator

tiles = pxt.create_view(
    'sam3_demo/tiles',
    images.where(images.name == 'boneyard'),
    iterator=tile_iterator(
        images.image, tile_size=(1006, 1006), overlap=(45, 45)
    ),
)

tiles.add_computed_column(
    segmented_tile=overlay_segmentation(
        tiles.tile,
        sam3_for_segmentation(tiles.tile, text='aircraft').masks,
        draw_contours=True,
    )
)

tiles.group_by(tiles.image).select(
    stitched=stitch_tiles(
        tiles.pos,
        tiles.segmented_tile,
        tiles.tile_box,
        tiles.image.width,
        tiles.image.height,
    )
).collect()


# %%NBQA-CELL-SEPe2a9c4
images.select(
    images.image,
    segmented=overlay_segmentation(
        images.image,
        sam3_for_segmentation(images.image, text='lung').masks,
        draw_contours=True,
    ),
).where(images.name == 'chest_xray').collect()


# %%NBQA-CELL-SEPe2a9c4
images.select(
    images.image,
    segmented=overlay_segmentation(
        images.image,
        sam3_for_segmentation(images.image, text='solar panel').masks,
        draw_contours=True,
    ),
).where(images.name == 'solar_farm').collect()
