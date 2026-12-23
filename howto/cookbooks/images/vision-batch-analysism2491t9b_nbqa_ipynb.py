# %%NBQA-CELL-SEPe2a9c4
hash(0xC9F0179B)

import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import openai

# Create a fresh directory
pxt.drop_dir('vision_demo', force=True)
pxt.create_dir('vision_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('vision_demo/images', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
# Insert sample images
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000090.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000106.jpg'
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View loaded images
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Define the prompt
messages = [
    {
        'role': 'user',
        'content': [
            {
                'type': 'text',
                'text': 'Describe this image in one sentence.',
            },
            {'type': 'image_url', 'image_url': t.image},
        ],
    }
]

# Add computed column for AI analysis using openai.chat_completions()
t.add_computed_column(
    description=openai.chat_completions(messages, model='gpt-4o-mini')
)


# %%NBQA-CELL-SEPe2a9c4
# View results: image alongside its AI-generated description
t.select(
    t.image,
    t.description,
    t.description['choices'][0]['message']['content'],
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Insert a new image - analysis happens automatically
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000139.jpg'
        }
    ]
)

# View all results including the new image
t.select(
    t.image,
    t.description,
    t.description['choices'][0]['message']['content'],
).collect()
