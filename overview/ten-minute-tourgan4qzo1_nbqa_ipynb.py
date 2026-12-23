# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Create the directory `demo`, dropping it first (if it exists)
# to ensure a clean environment.
pxt.drop_dir('demo', force=True)
pxt.create_dir('demo')

# Create the table `demo/first` with a single column `input_image`
t = pxt.create_table('demo/first', {'input_image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
t.describe()


# %%NBQA-CELL-SEPe2a9c4
t.count()


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'input_image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000025.jpg'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
t.head()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import huggingface

t.add_computed_column(
    detections=huggingface.detr_for_object_detection(
        t.input_image, model_id='facebook/detr-resnet-50'
    )
)


# %%NBQA-CELL-SEPe2a9c4
t.head()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(detections_text=t.detections.label_text)
t.head()


# %%NBQA-CELL-SEPe2a9c4
t.describe()


# %%NBQA-CELL-SEPe2a9c4
more_images = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000030.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000034.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000042.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000061.jpg',
]
t.insert({'input_image': image} for image in more_images)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.input_image, t.detections_text).head()


# %%NBQA-CELL-SEPe2a9c4
# Clear all variables in the notebook
hash(0xDA2404D8)

# Instantiate a new client object
import pixeltable as pxt

t = pxt.get_table('demo/first')

# Display just the first two rows, to avoid cluttering the tutorial
t.select(t.input_image, t.detections_text).head(2)


# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass(
        'Enter your OpenAI API key:'
    )


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import openai

# Construct a message dict for OpenAI. It follows the same pattern
# as the OpenAI SDK, except that in place of an image URL, we can
# put a reference to our image column, and Pixeltable will do the
# substitution once for each row of the table.

messages = [
    {
        'role': 'user',
        'content': [
            {'type': 'text', 'text': "What's in this image?"},
            {'type': 'image_url', 'image_url': t.input_image},
        ],
    }
]

t.add_computed_column(
    vision=openai.chat_completions(messages, model='gpt-4o-mini')
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.input_image, t.detections_text, t.vision).head()


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.input_image,
    t.detections_text,
    t.vision['choices'][0]['message']['content'],
).head()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(rot_image=t.input_image.rotate(180))

# This is identical to the preceding messages dict, but with
# `t.rot_image` in place of `t.input_image`.

messages = [
    {
        'role': 'user',
        'content': [
            {'type': 'text', 'text': "What's in this image?"},
            {'type': 'image_url', 'image_url': t.rot_image},
        ],
    }
]

t.add_computed_column(
    rot_vision=openai.chat_completions(messages, model='gpt-4o-mini')
)


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.rot_image, t.rot_vision['choices'][0]['message']['content']
).head()


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def top_detection(detect: dict) -> str:
    scores = detect['scores']
    label_text = detect['label_text']
    # Get the index of the object with the highest confidence
    i = scores.index(max(scores))
    # Return the corresponding label
    return label_text[i]


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(top=top_detection(t.detections))


# %%NBQA-CELL-SEPe2a9c4
t.select(t.detections_text, t.top).show()
