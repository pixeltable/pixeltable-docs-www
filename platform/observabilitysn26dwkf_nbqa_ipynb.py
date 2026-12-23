# %%NBQA-CELL-SEPe2a9c4
import opentelemetry.instrumentation.pixeltable as pxt_otel
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider

pxt_otel.init(
    span_level='debug'
)  # 'debug' adds per-row, per-UDF, and per-file spans to the default 'info' level


# fail loud instead of silently dropping every span: a no-op ProxyTracerProvider means the SDK never came up
assert isinstance(trace.get_tracer_provider(), TracerProvider), (
    'OpenTelemetry is INERT: no OTLP endpoint was configured. '
    'Set the env vars (or config.toml) above, restart the kernel, and run this cell first.'
)
print('OTel bridge active')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.create_dir('otel_demo', if_exists='replace_force')

t = pxt.create_table(
    'otel_demo.images', {'img': pxt.Image, 'caption': pxt.String}
)
t.add_computed_column(thumb=t.img.resize((64, 64)))
t.add_computed_column(gray=t.img.convert('L'))
t.add_computed_column(meta=t.img.get_metadata())

v = pxt.create_view(
    'otel_demo.thumbs',
    t,
    additional_columns={'thumb_rot': t.thumb.rotate(90)},
)


# %%NBQA-CELL-SEPe2a9c4
base = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images'
rows = [
    {
        'img': f'{base}/000000000001.jpg',
        'caption': 'a green and cream taxi parked at the curb',
    },
    {
        'img': f'{base}/000000000016.jpg',
        'caption': 'a baseball player mid-swing',
    },
    {
        'img': f'{base}/000000000019.jpg',
        'caption': 'two cows lying in a grassy pasture',
    },
    {
        'img': f'{base}/000000000025.jpg',
        'caption': 'giraffes browsing leaves from a tree',
    },
]
t.insert(rows)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sentence_transformer

t.add_embedding_index(
    'caption',
    embedding=sentence_transformer.using(model_id='all-MiniLM-L6-v2'),
)
t.order_by(t.caption.similarity(string='a farm animal'), asc=False).limit(
    1
).select(t.caption).collect()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(entropy=t.gray.entropy())
t.update({'caption': t.caption.upper()})
t.revert()
t.select(t.caption, t.entropy).collect()


# %%NBQA-CELL-SEPe2a9c4
pxt.drop_table('otel_demo.thumbs')
pxt.drop_table('otel_demo.images')
pxt.drop_dir('otel_demo')
