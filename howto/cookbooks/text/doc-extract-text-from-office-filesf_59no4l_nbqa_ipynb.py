# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.document import document_splitter

# Create a fresh directory (drop existing if present)
pxt.drop_dir('office_docs', force=True)
pxt.create_dir('office_docs')


# %%NBQA-CELL-SEPe2a9c4
# Create table for office documents
docs = pxt.create_table('office_docs/documents', {'doc': pxt.Document})


# %%NBQA-CELL-SEPe2a9c4
# Sample PowerPoint from Pixeltable repo
# Replace with your own PPTX, DOCX, or XLSX files
sample_url = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/calpy.pptx'

docs.insert([{'doc': sample_url}])


# %%NBQA-CELL-SEPe2a9c4
# Create a view to extract full document text
full_text = pxt.create_view(
    'office_docs/full_text',
    docs,
    iterator=document_splitter(
        document=docs.doc,
        separators='',  # No splitting - extract full document
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# Preview extracted text
full_text.select(full_text.doc, full_text.text).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Create view that splits by headings
by_heading = pxt.create_view(
    'office_docs/by_heading',
    docs,
    iterator=document_splitter(
        document=docs.doc,
        separators='heading',
        metadata='heading',  # Preserve heading structure
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# View chunks with their headings
by_heading.select(by_heading.heading, by_heading.text).head(5)


# %%NBQA-CELL-SEPe2a9c4
# Create view with token-based splitting
by_tokens = pxt.create_view(
    'office_docs/by_tokens',
    docs,
    iterator=document_splitter(
        document=docs.doc,
        separators='heading,token_limit',  # Split by heading first, then by tokens
        limit=512,  # Maximum tokens per chunk
        overlap=50,  # Overlap between chunks to preserve context
        metadata='heading',
    ),
)


# %%NBQA-CELL-SEPe2a9c4
# Preview chunks with token limits
by_tokens.select(by_tokens.doc, by_tokens.heading, by_tokens.text).head(3)


# %%NBQA-CELL-SEPe2a9c4
# Find chunks containing specific keywords
by_tokens.where(by_tokens.text.contains('Python')).select(
    by_tokens.doc, by_tokens.text
).head(3)
