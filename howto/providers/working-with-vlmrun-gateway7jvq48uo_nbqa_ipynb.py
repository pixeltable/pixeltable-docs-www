# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'VLMRUN_API_KEY' not in os.environ:
    os.environ['VLMRUN_API_KEY'] = getpass.getpass(
        'Enter your VLM Run API key:'
    )


# %%NBQA-CELL-SEPe2a9c4
import json
import pixeltable as pxt
from pixeltable.functions import vlmrun_gateway

# Remove the 'vlmrun_gateway_demo' directory and its contents, if it exists
pxt.drop_dir('vlmrun_gateway_demo', force=True)
pxt.create_dir('vlmrun_gateway_demo')

SAMPLES = (
    'https://storage.googleapis.com/vlm-data-public-prod/hub/examples'
)


# %%NBQA-CELL-SEPe2a9c4
docs = pxt.create_table('vlmrun_gateway_demo/docs', {'doc': pxt.Document})
docs.add_computed_column(pages=vlmrun_gateway.ocr(docs.doc, dpi=150))

# The first page's text, as Markdown
docs.add_computed_column(
    first_page=docs.pages.pages[0].content['items'][0].text
)


# %%NBQA-CELL-SEPe2a9c4
docs.insert([{'doc': f'{SAMPLES}/document.invoice/sample-invoice.pdf'}])
docs.select(
    npages=docs.pages.document_npages, first_page=docs.first_page
).collect()


# %%NBQA-CELL-SEPe2a9c4
receipts = pxt.create_table(
    'vlmrun_gateway_demo/receipts', {'image': pxt.Image}
)
messages = [
    {
        'role': 'user',
        'content': [
            {
                'type': 'text',
                'text': 'Extract the merchant and the total.',
            },
            {'type': 'image_url', 'image_url': receipts.image},
        ],
    }
]
receipt_schema = {
    'type': 'object',
    'properties': {
        'merchant': {'type': 'string'},
        'total': {'type': 'number'},
    },
    'required': ['merchant', 'total'],
}
receipts.add_computed_column(
    response=vlmrun_gateway.chat_completions(
        messages,
        model='qwen/qwen3.8-27b',
        model_kwargs={
            'response_format': {
                'type': 'json_schema',
                'json_schema': {
                    'name': 'receipt',
                    'schema': receipt_schema,
                },
            }
        },
    )
)


# The reply is a JSON string; parse it into a JSON column
@pxt.udf
def parse_json(s: str) -> pxt.Json:
    return json.loads(s)


receipts.add_computed_column(
    receipt=parse_json(receipts.response.choices[0].message.content)
)


# %%NBQA-CELL-SEPe2a9c4
receipts.insert(
    [{'image': f'{SAMPLES}/document.receipt/playground/2.jpg'}]
)
receipts.select(
    receipts.receipt, cost=receipts.response.usage.cost
).collect()


# %%NBQA-CELL-SEPe2a9c4
photos = pxt.create_table(
    'vlmrun_gateway_demo/photos', {'image': pxt.Image}
)
photos.add_computed_column(
    cars=vlmrun_gateway.analyze(
        photos.image,
        model='facebook/sam3.1',
        method='segment',
        method_params={'prompt': 'car', 'mask_format': 'none'},
    )
)
photos.insert(
    [
        {'image': f'{SAMPLES}/image.caption/car.jpg'},
        {'image': f'{SAMPLES}/image.generation/sf-golden-gate.jpg'},
    ]
)
photos.select(photos.image, photos.cars.content['items']).collect()


# %%NBQA-CELL-SEPe2a9c4
photos.add_embedding_index(
    photos.image,
    embedding=vlmrun_gateway.embeddings.using(
        model='qwen/qwen3-vl-embedding-2b'
    ),
)
sim = photos.image.similarity(string='a bridge over the water')
photos.order_by(sim, asc=False).limit(2).select(
    photos.image, sim
).collect()


# %%NBQA-CELL-SEPe2a9c4
audio = pxt.create_table(
    'vlmrun_gateway_demo/audio', {'audio': pxt.Audio}
)
audio.add_computed_column(
    transcript=vlmrun_gateway.transcriptions(audio.audio)
)
speech = f'{SAMPLES}/audio.transcription-summary/two_minute_rules.mp3'
audio.insert([{'audio': speech}])
audio.select(audio.transcript.text).collect()
