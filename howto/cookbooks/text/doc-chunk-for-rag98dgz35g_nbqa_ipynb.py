# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.document import document_splitter
from pixeltable.functions.huggingface import sentence_transformer

# Create a fresh directory
pxt.drop_dir('rag_demo', force=True)
pxt.create_dir('rag_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for documents
docs = pxt.create_table('rag_demo/documents', {'document': pxt.Document})


# %%NBQA-CELL-SEPe2a9c4
# Insert a sample PDF
docs.insert(
    [
        {
            'document': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/rag-demo/Argus-Market-Digest-June-2024.pdf'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Create a view that splits documents into chunks
chunks = pxt.create_view(
    'rag_demo/chunks',
    docs,
    iterator=document_splitter(
        docs.document,
        separators='sentence,token_limit',  # Split by sentence with token limit
        limit=300,  # Max 300 tokens per chunk
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# View the chunks
chunks.select(chunks.text).head(5)


# %%NBQA-CELL-SEPe2a9c4
# Add embedding index for semantic search
chunks.add_embedding_index(
    column='text',
    string_embed=sentence_transformer.using(model_id='all-MiniLM-L6-v2'),
)


# %%NBQA-CELL-SEPe2a9c4
# Search for relevant chunks
query = 'market trends'
sim = chunks.text.similarity(string=query)

results = (
    chunks.order_by(sim, asc=False)
    .select(chunks.text, score=sim)
    .limit(3)
)
results.collect()
