# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'VLMRUN_API_KEY' not in os.environ:
    os.environ['VLMRUN_API_KEY'] = getpass.getpass('VLM Run API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import vlmrun

MODEL = 'vlmrun-orion-2:auto'

pxt.create_dir('vlmrun_demo', if_exists='replace_force')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'vlmrun_demo.text_chat',
    {'prompt': pxt.String},
    if_exists='replace_force',
)

messages = [{'role': 'user', 'content': t.prompt}]
t.add_computed_column(
    response=vlmrun.chat_completions(messages, model=MODEL)
)
t.add_computed_column(
    answer=t.response['choices'][0]['message']['content']
)

t.insert(prompt='What is structured data extraction?')
t.select(t.prompt, t.answer).collect()


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'vlmrun_demo.image_chat',
    {'image': pxt.Image},
    if_exists='replace_force',
)

messages = [
    {
        'role': 'user',
        'content': [
            {'type': 'text', 'text': 'Describe this image briefly'},
            {'type': 'image_url', 'image_url': t.image},
        ],
    }
]
t.add_computed_column(
    response=vlmrun.chat_completions(messages, model=MODEL)
)
t.add_computed_column(
    description=t.response['choices'][0]['message']['content']
)

t.insert(
    image='https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg'
)
t.select(t.image, t.description).collect()


# %%NBQA-CELL-SEPe2a9c4
SAMPLE_PDF = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/tests/data/documents/layout-parser-paper.pdf'

t = pxt.create_table(
    'vlmrun_demo.doc_chat',
    {'document': pxt.Document},
    if_exists='replace_force',
)

messages = [
    {
        'role': 'user',
        'content': [
            {
                'type': 'text',
                'text': 'What is this document about? Summarize in one sentence.',
            },
            {'type': 'file_url', 'file_url': t.document},
        ],
    }
]
t.add_computed_column(
    response=vlmrun.chat_completions(
        messages, model=MODEL, model_kwargs={'toolsets': ['document']}
    )
)
t.add_computed_column(
    summary=t.response['choices'][0]['message']['content']
)

t.insert(document=SAMPLE_PDF)
t.select(t.summary).collect()


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'vlmrun_demo.image_gen',
    {'prompt': pxt.String},
    if_exists='replace_force',
)
t.add_computed_column(image=vlmrun.generate_image(t.prompt, model=MODEL))

t.insert(prompt='A futuristic cityscape at sunset with flying cars')
t.select(t.prompt, t.image).collect()


# %%NBQA-CELL-SEPe2a9c4
EXAMPLE_IMAGE = 'https://storage.googleapis.com/vlm-data-public-prod/hub/examples/image.agent/lunch-skyscraper.jpg'

t = pxt.create_table(
    'vlmrun_demo.image_edit',
    {'image': pxt.Image},
    if_exists='replace_force',
)
t.add_computed_column(
    blurred=vlmrun.generate_image(
        'Blur all the faces in this image', image=t.image, model=MODEL
    )
)

t.insert(image=EXAMPLE_IMAGE)
t.select(t.image, t.blurred).collect()


# %%NBQA-CELL-SEPe2a9c4
EXAMPLE_IMAGE = 'https://storage.googleapis.com/vlm-data-public-prod/hub/examples/image.agent/lunch-skyscraper.jpg'

t = pxt.create_table(
    'vlmrun_demo.annotation',
    {'image': pxt.Image},
    if_exists='replace_force',
)
t.add_computed_column(
    annotated=vlmrun.annotate_image(
        'Draw bounding boxes around all people', t.image, model=MODEL
    )
)

t.insert(image=EXAMPLE_IMAGE)
t.select(t.image, t.annotated).collect()


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'vlmrun_demo.video_gen',
    {'prompt': pxt.String},
    if_exists='replace_force',
)
t.add_computed_column(video=vlmrun.generate_video(t.prompt, model=MODEL))

t.insert(
    prompt='Create a 3 second long video of a red dot bouncing across the screen'
)
t.select(t.prompt, t.video).collect()


# %%NBQA-CELL-SEPe2a9c4
SAMPLE_PDF = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/tests/data/documents/Vector_database.pdf'

t = pxt.create_table(
    'vlmrun_demo.redaction',
    {'document': pxt.Document},
    if_exists='replace_force',
)
t.add_computed_column(
    redacted=vlmrun.generate_document(
        'Produce a redacted version of this PDF: draw black redaction boxes over all person names, '
        'keeping the rest visually identical. Return the rendered PDF file.',
        t.document,
        model=MODEL,
    )
)

t.insert(document=SAMPLE_PDF)
t.select(t.document, t.redacted).collect()
