# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.openai import chat_completions, embeddings

# Create a fresh directory
pxt.drop_dir('rag_demo', force=True)
pxt.create_dir('rag_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for document chunks
chunks = pxt.create_table(
    'rag_demo/chunks', {'doc_id': pxt.String, 'chunk_text': pxt.String}
)


# %%NBQA-CELL-SEPe2a9c4
# Add embedding index for semantic search
chunks.add_embedding_index(
    column='chunk_text',
    string_embed=embeddings.using(model='text-embedding-3-small'),
)


# %%NBQA-CELL-SEPe2a9c4
# Sample knowledge base (in production, load from files/database)
documents = [
    {
        'doc_id': 'password-reset',
        'chunk_text': 'To reset your password, go to the login page and click "Forgot Password". Enter your email address and you will receive a reset link within 5 minutes. The link expires after 24 hours.',
    },
    {
        'doc_id': 'password-reset',
        'chunk_text': 'Password requirements: minimum 8 characters, at least one uppercase letter, one number, and one special character. Passwords expire every 90 days for security.',
    },
    {
        'doc_id': 'account-settings',
        'chunk_text': 'To update your profile, navigate to Settings > Account. You can change your display name, email address, and notification preferences. Changes take effect immediately.',
    },
    {
        'doc_id': 'billing',
        'chunk_text': 'Billing occurs on the first of each month. You can view invoices under Settings > Billing. To change your payment method, click "Update Payment" and enter your new card details.',
    },
    {
        'doc_id': 'api-access',
        'chunk_text': 'API keys can be generated in Settings > Developer. Each key has configurable permissions. Rate limits are 1000 requests per minute for standard plans, 10000 for enterprise.',
    },
]

chunks.insert(documents)


# %%NBQA-CELL-SEPe2a9c4
# Define a query function that retrieves context
@pxt.query
def retrieve_context(query: str, top_k: int = 3):
    """Retrieve the most relevant chunks for a query."""
    sim = chunks.chunk_text.similarity(string=query)
    return (
        chunks.where(sim > 0.5)
        .order_by(sim, asc=False)
        .limit(top_k)
        .select(doc_id=chunks.doc_id, text=chunks.chunk_text)
    )


# %%NBQA-CELL-SEPe2a9c4
# View retrieved context for a query
query = 'What are the key features?'
context_chunks = retrieve_context(query)
context_chunks


# %%NBQA-CELL-SEPe2a9c4
# Create a table for questions/answers
qa = pxt.create_table('rag_demo/qa', {'question': pxt.String})


# %%NBQA-CELL-SEPe2a9c4
# Add retrieval step
qa.add_computed_column(context=retrieve_context(qa.question, top_k=3))


# %%NBQA-CELL-SEPe2a9c4
# Build the RAG prompt
@pxt.udf
def build_rag_prompt(question: str, context: list[dict]) -> str:
    context_text = '\n\n'.join(
        [f'[{c["doc_id"]}]: {c["text"]}' for c in context]
    )
    return f"""Answer the question based only on the provided context. If the context doesn't contain the answer, say "I don't have information about that."

Context:
{context_text}

Question: {question}

Answer:"""


qa.add_computed_column(prompt=build_rag_prompt(qa.question, qa.context))


# %%NBQA-CELL-SEPe2a9c4
# Generate answer
qa.add_computed_column(
    response=chat_completions(
        messages=[{'role': 'user', 'content': qa.prompt}],
        model='gpt-4o-mini',
    )
)
qa.add_computed_column(answer=qa.response.choices[0].message.content)


# %%NBQA-CELL-SEPe2a9c4
# Insert questions
questions = [
    {'question': 'How do I reset my password?'},
    {'question': 'What are the API rate limits?'},
    {'question': 'When am I billed?'},
]

qa.insert(questions)


# %%NBQA-CELL-SEPe2a9c4
# View answers
qa.select(qa.question, qa.answer).collect()
