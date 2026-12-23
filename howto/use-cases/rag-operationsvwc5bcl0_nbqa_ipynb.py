# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Ensure a clean slate for the demo
pxt.drop_dir('rag_ops_demo', force=True)
# Create the Pixeltable workspace
pxt.create_dir('rag_ops_demo')


# %%NBQA-CELL-SEPe2a9c4
docs = pxt.create_table('rag_ops_demo/docs', {'source_doc': pxt.Document})


# %%NBQA-CELL-SEPe2a9c4
docs


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.document import document_splitter

sentences = pxt.create_view(
    'rag_ops_demo/sentences',  # Name of the view
    docs,  # Table from which the view is derived
    iterator=document_splitter(
        docs.source_doc,
        separators='sentence',  # Chunk docs into sentences
        metadata='title,heading',
    ),
)


# %%NBQA-CELL-SEPe2a9c4
sentences


# %%NBQA-CELL-SEPe2a9c4
docs.insert(
    [
        {
            'source_doc': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/rag-demo/Argus-Market-Digest-June-2024.pdf'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
docs.select(docs.source_doc.fileurl).show()


# %%NBQA-CELL-SEPe2a9c4
sentences.select(sentences.text, sentences.heading).show(20)


# %%NBQA-CELL-SEPe2a9c4
chunks = pxt.create_view(
    'rag_ops_demo/chunks',
    docs,
    iterator=document_splitter(
        docs.source_doc,
        separators='sentence,token_limit',
        limit=2048,
        overlap=0,
        metadata='title,heading',
    ),
)


# %%NBQA-CELL-SEPe2a9c4
short_chunks = pxt.create_view(
    'rag_ops_demo/short_chunks',
    docs,
    iterator=document_splitter(
        docs.source_doc,
        separators='sentence,token_limit',
        limit=72,
        overlap=0,
        metadata='title,heading',
    ),
)


# %%NBQA-CELL-SEPe2a9c4
short_char_chunks = pxt.create_view(
    'rag_ops_demo/short_char_chunks',
    docs,
    iterator=document_splitter(
        docs.source_doc,
        separators='sentence,char_limit',
        limit=72,
        overlap=0,
        metadata='title,heading',
    ),
)


# %%NBQA-CELL-SEPe2a9c4
chunks.select(chunks.text, chunks.heading).show(20)


# %%NBQA-CELL-SEPe2a9c4
short_chunks.select(short_chunks.text, short_chunks.heading).show(20)


# %%NBQA-CELL-SEPe2a9c4
short_char_chunks.select(
    short_char_chunks.text, short_char_chunks.heading
).show(20)


# %%NBQA-CELL-SEPe2a9c4
urls = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/rag-demo/Argus-Market-Watch-June-2024.pdf',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/rag-demo/Company-Research-Alphabet.pdf',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/rag-demo/Zacks-Nvidia-Report.pdf',
]
docs.insert({'source_doc': url} for url in urls)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sentence_transformer

chunks.add_computed_column(
    minilm_embed=sentence_transformer(
        chunks.text, model_id='paraphrase-MiniLM-L6-v2'
    )
)


# %%NBQA-CELL-SEPe2a9c4
chunks


# %%NBQA-CELL-SEPe2a9c4
chunks.select(chunks.text, chunks.heading, chunks.minilm_embed).head()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import clip

chunks.add_computed_column(
    clip_embed=clip(chunks.text, model_id='openai/clip-vit-base-patch32')
)


# %%NBQA-CELL-SEPe2a9c4
chunks


# %%NBQA-CELL-SEPe2a9c4
chunks.select(chunks.text, chunks.heading, chunks.clip_embed).head()
