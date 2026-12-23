# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'VOYAGE_API_KEY' not in os.environ:
    os.environ['VOYAGE_API_KEY'] = getpass.getpass(
        'Enter your Voyage AI API key:'
    )


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'voyageai_demo' directory and its contents, if it exists
pxt.drop_dir('voyageai_demo', force=True)
pxt.create_dir('voyageai_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import voyageai

# Create a table for document embeddings
docs_t = pxt.create_table('voyageai_demo/documents', {'text': pxt.String})

# Add computed column with Voyage embeddings
docs_t.add_computed_column(
    embedding=voyageai.embeddings(
        docs_t.text, model='voyage-3.5', input_type='document'
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert some sample documents
documents = [
    'The Mediterranean diet emphasizes fish, olive oil, and vegetables, believed to reduce chronic diseases.',
    'Photosynthesis in plants converts light energy into glucose and produces essential oxygen.',
    '20th-century innovations, from radios to smartphones, centered on electronic advancements.',
    'Rivers provide water, irrigation, and habitat for aquatic species, vital for ecosystems.',
    "Apple's conference call to discuss fourth fiscal quarter results is scheduled for Thursday, November 2, 2023.",
    "Shakespeare's works, like 'Hamlet' and 'A Midsummer Night's Dream,' endure in literature.",
]

docs_t.insert({'text': doc} for doc in documents)


# %%NBQA-CELL-SEPe2a9c4
# View the embeddings
docs_t.select(docs_t.text, docs_t.embedding).head(3)


# %%NBQA-CELL-SEPe2a9c4
# Create a table with an embedding index
search_t = pxt.create_table('voyageai_demo/search', {'text': pxt.String})

# Add embedding index for similarity search
embed_fn = voyageai.embeddings.using(
    model='voyage-3.5', input_type='document'
)
search_t.add_embedding_index('text', string_embed=embed_fn)


# %%NBQA-CELL-SEPe2a9c4
# Insert documents
search_t.insert({'text': doc} for doc in documents)


# %%NBQA-CELL-SEPe2a9c4
# Perform similarity search
sim = search_t.text.similarity(
    string='What are the health benefits of Mediterranean food?'
)
search_t.order_by(sim, asc=False).limit(3).select(
    search_t.text, score=sim
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for reranking
rerank_t = pxt.create_table(
    'voyageai_demo/rerank', {'query': pxt.String, 'documents': pxt.Json}
)

# Add computed column with reranking results
rerank_t.add_computed_column(
    reranked=voyageai.rerank(
        rerank_t.query, rerank_t.documents, model='rerank-2.5', top_k=3
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert query and documents to rerank
rerank_t.insert(
    [
        {
            'query': "When is Apple's conference call scheduled?",
            'documents': documents,
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Add computed column to extract top results using JSON path
rerank_t.add_computed_column(top_results=rerank_t.reranked['results'])


# %%NBQA-CELL-SEPe2a9c4
# Extract the top result's document and score
rerank_t.select(
    rerank_t.query,
    top_document=rerank_t.top_results[0]['document'],
    top_score=rerank_t.top_results[0]['relevance_score'],
).collect()


# %%NBQA-CELL-SEPe2a9c4
# View reranking results
rerank_t.select(rerank_t.query, rerank_t.top_results).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for multimodal embeddings
mm_t = pxt.create_table(
    'voyageai_demo/multimodal',
    {'image': pxt.Image, 'caption': pxt.String},
    if_exists='replace',
)

# Add computed columns for image and text embeddings
# multimodal_embed can embed either images or text independently
mm_t.add_computed_column(
    image_embedding=voyageai.multimodal_embed(
        mm_t.image, model='voyage-multimodal-3.5', input_type='document'
    )
)
mm_t.add_computed_column(
    text_embedding=voyageai.multimodal_embed(
        mm_t.caption, model='voyage-multimodal-3.5', input_type='document'
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a sample image with caption
mm_t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000139.jpg',
            'caption': 'A person standing next to an elephant',
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View the multimodal embeddings
mm_t.select(
    mm_t.image, mm_t.caption, mm_t.image_embedding, mm_t.text_embedding
).head()
