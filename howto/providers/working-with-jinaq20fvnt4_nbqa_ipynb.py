# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'JINA_API_KEY' not in os.environ:
    os.environ['JINA_API_KEY'] = getpass.getpass(
        'Enter your Jina AI API key: '
    )


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'jina_demo' directory and its contents, if it exists
pxt.drop_dir('jina_demo', force=True)
pxt.create_dir('jina_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import jina

# Create a table for document embeddings
docs_t = pxt.create_table('jina_demo.documents', {'text': pxt.String})

# Add computed column with Jina embeddings
# task='retrieval.passage' optimizes embeddings for documents to be searched
docs_t.add_computed_column(
    embedding=jina.embeddings(
        docs_t.text, model='jina-embeddings-v3', task='retrieval.passage'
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
# Create a table for multilingual content
multilingual_t = pxt.create_table(
    'jina_demo.multilingual', {'text': pxt.String, 'language': pxt.String}
)

multilingual_t.add_computed_column(
    embedding=jina.embeddings(
        multilingual_t.text,
        model='jina-embeddings-v3',
        task='text-matching',
    )
)

# Insert texts in different languages (all about organic skincare)
multilingual_t.insert(
    [
        {
            'text': 'Organic skincare for sensitive skin with aloe vera and chamomile.',
            'language': 'English',
        },
        {
            'text': 'Bio-Hautpflege für empfindliche Haut mit Aloe Vera und Kamille.',
            'language': 'German',
        },
        {
            'text': 'Cuidado de la piel orgánico para piel sensible con aloe vera y manzanilla.',
            'language': 'Spanish',
        },
        {
            'text': '针对敏感肌专门设计的天然有机护肤产品',
            'language': 'Chinese',
        },
    ]
)

multilingual_t.select(
    multilingual_t.language, multilingual_t.text
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table with an embedding index
search_t = pxt.create_table('jina_demo.search', {'text': pxt.String})

# Add embedding index for similarity search
embed_fn = jina.embeddings.using(
    model='jina-embeddings-v3', task='retrieval.passage'
)
search_t.add_embedding_index('text', string_embed=embed_fn)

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
# Create a table for reranking queries
rerank_t = pxt.create_table(
    'jina_demo.rerank',
    {'query': pxt.String, 'documents': pxt.Json},
    if_exists='replace',
)

# Add computed column for reranking
rerank_t.add_computed_column(
    reranked=jina.rerank(
        rerank_t.query,
        rerank_t.documents,
        model='jina-reranker-v2-base-multilingual',
        top_n=3,
        return_documents=True,
    )
)

# Insert a query with candidate documents
rerank_t.insert(
    query="When is Apple's conference call scheduled?",
    documents=documents,
)


# %%NBQA-CELL-SEPe2a9c4
# View the reranked results
result = rerank_t.select(rerank_t.reranked).collect()
result['reranked'][0]
