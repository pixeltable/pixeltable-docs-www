# %%NBQA-CELL-SEPe2a9c4
import datasets
import numpy as np
import pixeltable as pxt

pxt.drop_dir('hf_demo', force=True)
pxt.create_dir('hf_demo')

# Load a dataset with images
padoru = datasets.load_dataset(
    'not-lain/padoru', split='train'
).select_columns(['Image', 'ImageSize', 'Name', 'ImageSource'])

# Import into Pixeltable
images = pxt.create_table('hf_demo/images', source=padoru)


# %%NBQA-CELL-SEPe2a9c4
images.head(3)


# %%NBQA-CELL-SEPe2a9c4
# Load a dataset with multiple splits
imdb = datasets.load_dataset('stanfordnlp/imdb')

# Import all splits, storing split info in 'split' column
reviews = pxt.create_table(
    'hf_demo/reviews',
    source=imdb,
    extra_args={'column_name_for_split': 'split'},
)


# %%NBQA-CELL-SEPe2a9c4
# Query by split
reviews.where(reviews.split == 'train').limit(3).select(
    reviews.text, reviews.label, reviews.split
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Count rows per split
reviews.group_by(reviews.split).select(
    reviews.split, count=pxt.functions.count(reviews.text)
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Wikipedia with pre-computed embeddings - specify array shape
wiki_ds = (
    datasets.load_dataset(
        'Cohere/wikipedia-2023-11-embed-multilingual-v3',
        'simple',
        split='train',
        streaming=True,
    )
    .select_columns(['url', 'title', 'text', 'emb'])
    .take(50)
)

wiki = pxt.create_table(
    'hf_demo/wiki_embeddings',
    source=wiki_ds,
    schema_overrides={'emb': pxt.Array[(1024,), np.float32]},
)


# %%NBQA-CELL-SEPe2a9c4
wiki.select(wiki.title, wiki.emb).limit(2).collect()


# %%NBQA-CELL-SEPe2a9c4
# Stream, filter, and sample before importing
streaming_ds = datasets.load_dataset(
    'stanfordnlp/imdb', split='train', streaming=True
)
positive_stream = streaming_ds.filter(lambda x: x['label'] == 1).take(50)


# %%NBQA-CELL-SEPe2a9c4
positive_samples = pxt.create_table(
    'hf_demo/positive_samples', source=positive_stream
)


# %%NBQA-CELL-SEPe2a9c4
positive_samples.select(
    positive_samples.text, positive_samples.label
).limit(2).collect()


# %%NBQA-CELL-SEPe2a9c4
# Import a small audio dataset
audio_ds = datasets.load_dataset(
    'hf-internal-testing/librispeech_asr_dummy',
    'clean',
    split='validation',
)

audio_table = pxt.create_table('hf_demo/audio_samples', source=audio_ds)
audio_table.select(audio_table.audio, audio_table.text).limit(2).collect()


# %%NBQA-CELL-SEPe2a9c4
# Insert more data from the same or similar dataset
more_audio = datasets.load_dataset(
    'hf-internal-testing/librispeech_asr_dummy',
    'clean',
    split='validation',
).select(range(5))

audio_table.insert(more_audio)
audio_table.count()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import clip

# Add CLIP embedding index for cross-modal image search
images.add_embedding_index(
    'Image', embedding=clip.using(model_id='openai/clip-vit-base-patch32')
)

# Search images using text
sim = images.Image.similarity(string='anime character with red clothes')
images.order_by(sim, asc=False).limit(3).select(
    images.Image, images.Name, sim=sim
).collect()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sentence_transformer

# Create table with text embedding index
sample_reviews = pxt.create_table(
    'hf_demo/sample_reviews',
    source=datasets.load_dataset('stanfordnlp/imdb', split='test').select(
        range(100)
    ),
)
sample_reviews.add_embedding_index(
    'text',
    string_embed=sentence_transformer.using(model_id='all-MiniLM-L6-v2'),
)

# Semantic search
query = 'great acting and cinematography'
sim = sample_reviews.text.similarity(string=query)
sample_reviews.order_by(sim, asc=False).limit(3).select(
    sample_reviews.text, sim=sim
).collect()
