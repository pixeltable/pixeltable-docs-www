# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.create_dir('detection_demo', if_exists='replace_force')
videos_table = pxt.create_table(
    'detection_demo/videos', {'video': pxt.Video}
)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.video import frame_iterator

frames_view = pxt.create_view(
    'detection_demo/frames',
    videos_table,
    iterator=frame_iterator(videos_table.video),
)


# %%NBQA-CELL-SEPe2a9c4
frames_view


# %%NBQA-CELL-SEPe2a9c4
videos_table.insert(
    [
        {
            'video': 'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/bangkok.mp4'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
videos_table.show()


# %%NBQA-CELL-SEPe2a9c4
frames_view.select(
    frames_view.pos,
    frames_view.frame,
    frames_view.frame.width,
    frames_view.frame.height,
).show(5)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.yolox import yolox

# Show the results of applying the `yolox_tiny` model
# to the first few frames in the table.

frames_view.select(
    frames_view.frame, yolox(frames_view.frame, model_id='yolox_tiny')
).head(3)


# %%NBQA-CELL-SEPe2a9c4
# Create a computed column to compute detections using the `yolox_tiny`
# model.
# We'll adjust the confidence threshold down a bit (the default is 0.5)
# to pick up even more bounding boxes.

frames_view.add_computed_column(
    detections_tiny=yolox(
        frames_view.frame, model_id='yolox_tiny', threshold=0.25
    )
)


# %%NBQA-CELL-SEPe2a9c4
frames_view


# %%NBQA-CELL-SEPe2a9c4
frames_view.select(frames_view.frame, frames_view.detections_tiny).show(3)


# %%NBQA-CELL-SEPe2a9c4
import pixeltable.functions as pxtf

frames_view.select(
    frames_view.frame,
    pxtf.vision.bboxes_draw(
        frames_view.frame, frames_view.detections_tiny.bboxes, width=4
    ),
).show(1)


# %%NBQA-CELL-SEPe2a9c4
frames_view.group_by(videos_table).select(
    pxt.functions.video.make_video(
        frames_view.pos,
        pxtf.vision.bboxes_draw(
            frames_view.frame, frames_view.detections_tiny.bboxes, width=4
        ),
    )
).show(1)


# %%NBQA-CELL-SEPe2a9c4
# Here we use the larger `yolox_m` (medium) model.

frames_view.add_computed_column(
    detections_m=yolox(
        frames_view.frame, model_id='yolox_m', threshold=0.25
    )
)


# %%NBQA-CELL-SEPe2a9c4
frames_view.group_by(videos_table).select(
    pxt.functions.video.make_video(
        frames_view.pos,
        pxtf.vision.bboxes_draw(
            frames_view.frame, frames_view.detections_tiny.bboxes, width=4
        ),
    ),
    pxt.functions.video.make_video(
        frames_view.pos,
        pxtf.vision.bboxes_draw(
            frames_view.frame, frames_view.detections_m.bboxes, width=4
        ),
    ),
).show(1)


# %%NBQA-CELL-SEPe2a9c4
frames_view.add_computed_column(
    detections_x=yolox(
        frames_view.frame, model_id='yolox_x', threshold=0.25
    )
)


# %%NBQA-CELL-SEPe2a9c4
frames_view


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.vision import eval_detections, mean_ap

frames_view.add_computed_column(
    eval_yolox_tiny=eval_detections(
        pred_bboxes=frames_view.detections_tiny.bboxes,
        pred_labels=frames_view.detections_tiny.labels,
        pred_scores=frames_view.detections_tiny.scores,
        gt_bboxes=frames_view.detections_x.bboxes,
        gt_labels=frames_view.detections_x.labels,
    )
)

frames_view.add_computed_column(
    eval_yolox_m=eval_detections(
        pred_bboxes=frames_view.detections_m.bboxes,
        pred_labels=frames_view.detections_m.labels,
        pred_scores=frames_view.detections_m.scores,
        gt_bboxes=frames_view.detections_x.bboxes,
        gt_labels=frames_view.detections_x.labels,
    )
)


# %%NBQA-CELL-SEPe2a9c4
frames_view.select(
    frames_view.eval_yolox_tiny, frames_view.eval_yolox_m
).show(1)


# %%NBQA-CELL-SEPe2a9c4
frames_view.select(
    mean_ap(frames_view.eval_yolox_tiny),
    mean_ap(frames_view.eval_yolox_m),
).show()
