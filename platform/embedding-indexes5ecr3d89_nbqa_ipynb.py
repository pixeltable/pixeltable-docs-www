# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Delete the `indices_demo` directory and its contents, if it exists
pxt.drop_dir('indices_demo', force=True)

# Create the directory and table to use for the demo
pxt.create_dir('indices_demo')
schema = {'id': pxt.Int, 'img': pxt.Image}
imgs = pxt.create_table('indices_demo/img_tbl', schema)


# %%NBQA-CELL-SEPe2a9c4
img_urls = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000030.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000034.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000042.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000049.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000057.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000061.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000063.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000064.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000069.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000071.jpg',
]
imgs.insert({'id': i, 'img': url} for i, url in enumerate(img_urls))


# %%NBQA-CELL-SEPe2a9c4
import PIL.Image
from pixeltable.functions.huggingface import clip

# create embedding index on the 'img' column
imgs.add_embedding_index(
    'img', embedding=clip.using(model_id='openai/clip-vit-base-patch32')
)


# %%NBQA-CELL-SEPe2a9c4
# retrieve the 'img' column of some row as a PIL.Image.Image
sample_img = imgs.select(imgs.img).collect()[6]['img']
sample_img


# %%NBQA-CELL-SEPe2a9c4
sim = imgs.img.similarity(image=sample_img)
res = (
    imgs.order_by(sim, asc=False)  # Order by descending similarity
    .limit(2)  # Limit number of results to 2
    .select(imgs.id, imgs.img, sim)
    .collect()  # Retrieve results now
)
res


# %%NBQA-CELL-SEPe2a9c4
res = (
    imgs.order_by(sim, asc=False)
    .where(imgs.id != 6)  # Additional clause
    .limit(2)
    .select(imgs.id, imgs.img, sim)
    .collect()
)
res


# %%NBQA-CELL-SEPe2a9c4
more_img_urls = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000080.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000090.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000106.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000108.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000139.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000285.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000632.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000724.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000776.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000785.jpg',
]
imgs.insert(
    {'id': 10 + i, 'img': url} for i, url in enumerate(more_img_urls)
)


# %%NBQA-CELL-SEPe2a9c4
sim = imgs.img.similarity(image=sample_img)
res = (
    imgs.order_by(sim, asc=False)
    .limit(2)
    .select(imgs.id, imgs.img, sim)
    .collect()
)
res


# %%NBQA-CELL-SEPe2a9c4
sim = imgs.img.similarity(string='train')  # String lookup
res = (
    imgs.order_by(sim, asc=False)
    .limit(2)
    .select(imgs.id, imgs.img, sim)
    .collect()
)
res


# %%NBQA-CELL-SEPe2a9c4
txts = pxt.create_table('indices_demo/text_tbl', {'text': pxt.String})
sentences = [
    'Pablo Ruiz Picasso (25 October 1881 – 8 April 1973) was a Spanish painter, sculptor, printmaker, ceramicist, and theatre designer who spent most of his adult life in France.',
    'One of the most influential artists of the 20th century, he is known for co-founding the Cubist movement, the invention of constructed sculpture,[8][9] the co-invention of collage, and for the wide variety of styles that he helped develop and explore.',
    "Among his most famous works are the proto-Cubist Les Demoiselles d'Avignon (1907) and the anti-war painting Guernica (1937), a dramatic portrayal of the bombing of Guernica by German and Italian air forces during the Spanish Civil War.",
    'Picasso demonstrated extraordinary artistic talent in his early years, painting in a naturalistic manner through his childhood and adolescence.',
    'During the first decade of the 20th century, his style changed as he experimented with different theories, techniques, and ideas.',
    'After 1906, the Fauvist work of the older artist Henri Matisse motivated Picasso to explore more radical styles, beginning a fruitful rivalry between the two artists, who subsequently were often paired by critics as the leaders of modern art.',
    "Picasso's output, especially in his early career, is often periodized.",
    'While the names of many of his later periods are debated, the most commonly accepted periods in his work are the Blue Period (1901–1904), the Rose Period (1904–1906), the African-influenced Period (1907–1909), Analytic Cubism (1909–1912), and Synthetic Cubism (1912–1919), also referred to as the Crystal period.',
    "Much of Picasso's work of the late 1910s and early 1920s is in a neoclassical style, and his work in the mid-1920s often has characteristics of Surrealism.",
    'His later work often combines elements of his earlier styles.',
]
txts.insert({'text': s} for s in sentences)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sentence_transformer

txts.add_embedding_index(
    'text',
    idx_name='minilm_idx',
    embedding=sentence_transformer.using(
        model_id='sentence-transformers/all-MiniLM-L12-v2'
    ),
)
txts.add_embedding_index(
    'text',
    idx_name='e5_idx',
    embedding=sentence_transformer.using(model_id='intfloat/e5-large-v2'),
)


# %%NBQA-CELL-SEPe2a9c4
sim = txts.text.similarity('cubism', idx='minilm_idx')
res = (
    txts.order_by(sim, asc=False)
    .limit(2)
    .select(txts.text, sim)
    .collect()
)
res


# %%NBQA-CELL-SEPe2a9c4
import numpy as np
import pixeltable as pxt

pxt.drop_table('indices_demo.precomputed', force=True)

# Table with a precomputed embedding column
precomputed = pxt.create_table(
    'indices_demo.precomputed',
    {'text': pxt.String, 'embedding': pxt.Array[(384,), np.float32]},
)

# Insert rows with precomputed vectors
rng = np.random.default_rng(42)
precomputed.insert(
    [
        {
            'text': 'sample sentence',
            'embedding': rng.random(384).tolist(),
        },
        {
            'text': 'another sentence',
            'embedding': rng.random(384).tolist(),
        },
    ]
)

# Index the Array column directly — no embedding function needed
precomputed.add_embedding_index('embedding', metric='cosine')


# %%NBQA-CELL-SEPe2a9c4
query_vector = rng.random(384)
sim = precomputed.embedding.similarity(vector=query_vector)
precomputed.order_by(sim, asc=False).limit(2).select(
    precomputed.text, sim
).collect()


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
import tensorflow as tf
import tensorflow_hub as hub
import tensorflow_text  # Necessary to ensure BERT dependencies are loaded


@pxt.udf
def bert(input: str) -> pxt.Array[(512,), np.float32]:
    """Computes text embeddings using the small_bert model."""
    preprocessor = hub.load(
        'https://tfhub.dev/tensorflow/bert_en_uncased_preprocess/3'
    )
    bert_model = hub.load(
        'https://tfhub.dev/tensorflow/small_bert/bert_en_uncased_L-4_H-512_A-8/2'
    )
    tensor = tf.constant([input])  # Convert the string to a tensor
    result = bert_model(preprocessor(tensor))['pooled_output']
    return result.numpy()[0, :]


# %%NBQA-CELL-SEPe2a9c4
txts.add_embedding_index('text', idx_name='bert_idx', embedding=bert)


# %%NBQA-CELL-SEPe2a9c4
sim = txts.text.similarity('cubism', idx='bert_idx')
res = (
    txts.order_by(sim, asc=False)
    .limit(2)
    .select(txts.text, sim)
    .collect()
)
res


# %%NBQA-CELL-SEPe2a9c4
txts.drop_embedding_index(idx_name='e5_idx')
