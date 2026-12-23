# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.drop_dir('demo', force=True)
pxt.create_dir('demo')


# %%NBQA-CELL-SEPe2a9c4
import datasets

# Download the first 50 images of the MNIST dataset
ds = datasets.load_dataset('ylecun/mnist', split='train[:50]')

# Import them into a Pixeltable table
t = pxt.create_table('demo/mnist', source=ds)


# %%NBQA-CELL-SEPe2a9c4
t.head(5)


# %%NBQA-CELL-SEPe2a9c4
t.image


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import vit_for_image_classification

t.add_computed_column(
    classification=vit_for_image_classification(
        t.image, model_id='farleyknight-org-username/vit-base-mnist'
    )
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.image, t.classification).head(3)


# %%NBQA-CELL-SEPe2a9c4
t


# %%NBQA-CELL-SEPe2a9c4
t.select(t.classification['labels']).head(3)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.classification.labels).head(3)


# %%NBQA-CELL-SEPe2a9c4
t.classification.labels


# %%NBQA-CELL-SEPe2a9c4
t.select(t.classification.labels[0]).head(3)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.classification.labels[:2]).head(3)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.classification.labels[10]).head(3)


# %%NBQA-CELL-SEPe2a9c4
# Use label_text to be consistent with t.label, which was given
# to us as a string

t.add_computed_column(pred_label=t.classification.label_text[0])
t


# %%NBQA-CELL-SEPe2a9c4
custom_dict = {
    # Keys must be strings; values can be any expressions
    'ground_truth': t.label,
    'prediction': t.pred_label,
    'is_correct': t.label == t.pred_label,
    # You can also use constants as values
    'engine': 'pixeltable',
}

t.select(t.image, custom_dict).head(5)


# %%NBQA-CELL-SEPe2a9c4
rot_model_result = vit_for_image_classification(
    t.image.rotate(90),
    model_id='farleyknight-org-username/vit-base-mnist',
)

t.select(t.image, rot_label=rot_model_result.labels[0]).head(5)


# %%NBQA-CELL-SEPe2a9c4
a = t.image.rotate(90)
b = pxt.functions.image.rotate(t.image, 90)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.image, t.label, t.label == '4', t.label < '5').head(5)


# %%NBQA-CELL-SEPe2a9c4
t.where(t.label == '4').select(t.image).show()


# %%NBQA-CELL-SEPe2a9c4
# Reuse `rot_model_result` from above, extracting
# the dominant label as a new expression

rot_label = rot_model_result.label_text[0]

# Select all the rows where the ground truth label is '5',
# and the "rotated" version of the model got it wrong
# (by returning something other than a '5')

t.where((t.label == '5') & (rot_label != '5')).select(
    t.image, t.label, rot_label=rot_label
).show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import clip

# Add a computed column that computes a CLIP embedding for each image
t.add_computed_column(
    clip=clip(t.image, model_id='openai/clip-vit-base-patch32')
)
t.select(t.image, t.clip).head(5)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.clip[0], t.clip[5:10], t.clip[-3:]).head(5)


# %%NBQA-CELL-SEPe2a9c4
import numpy as np

t.select(t.clip.apply(np.ndarray.dumps, col_type=pxt.String)).head(2)


# %%NBQA-CELL-SEPe2a9c4
# Select the text in position 0 of `t.classification.label_text`; since
# `t.classification.label_text` has type `pxt.Json`, so does
# `t.classification.label_text[0]`

t.classification.label_text[0].col_type


# %%NBQA-CELL-SEPe2a9c4
# Select the text in position 0 of `t.classification.label_text`, this time
# cast as a `pxt.String`

t.classification.label_text[0].astype(pxt.String).col_type


# %%NBQA-CELL-SEPe2a9c4
t.select(t.image, t.image.localpath).head(5)


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(channel=t.image.getchannel(1))


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(channel=t.image.getchannel(1), on_error='ignore')


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.image, t.channel, t.channel.errortype, t.channel.errormsg
).head(5)


# %%NBQA-CELL-SEPe2a9c4
t
