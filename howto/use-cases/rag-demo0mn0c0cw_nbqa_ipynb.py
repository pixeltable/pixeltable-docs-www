# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key:')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Ensure a clean slate for the demo
pxt.drop_dir('rag_demo', force=True)
pxt.create_dir('rag_demo')


# %%NBQA-CELL-SEPe2a9c4
base = 'https://github.com/pixeltable/pixeltable/raw/main/docs/resources/rag-demo/'
qa_url = base + 'Q-A-Rag.xlsx'
queries_t = pxt.create_table('rag_demo/queries', source=qa_url)


# %%NBQA-CELL-SEPe2a9c4
queries_t.head()


# %%NBQA-CELL-SEPe2a9c4
documents_t = pxt.create_table(
    'rag_demo/documents', {'document': pxt.Document}
)

documents_t


# %%NBQA-CELL-SEPe2a9c4
document_urls = [
    base + 'Argus-Market-Digest-June-2024.pdf',
    base + 'Argus-Market-Watch-June-2024.pdf',
    base + 'Company-Research-Alphabet.pdf',
    base + 'Jefferson-Amazon.pdf',
    base + 'Mclean-Equity-Alphabet.pdf',
    base + 'Zacks-Nvidia-Report.pdf',
]


# %%NBQA-CELL-SEPe2a9c4
documents_t.insert({'document': url} for url in document_urls[:3])
documents_t.show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.document import document_splitter

chunks_t = pxt.create_view(
    'rag_demo/chunks',
    documents_t,
    iterator=document_splitter(
        documents_t.document, separators='token_limit', limit=300
    ),
)


# %%NBQA-CELL-SEPe2a9c4
chunks_t


# %%NBQA-CELL-SEPe2a9c4
chunks_t.where(chunks_t.pos < 2).show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions.huggingface import sentence_transformer

chunks_t.add_embedding_index(
    'text',
    embedding=sentence_transformer.using(model_id='intfloat/e5-large-v2'),
)


# %%NBQA-CELL-SEPe2a9c4
query_text = 'What is the expected EPS for Nvidia in Q1 2026?'
sim = chunks_t.text.similarity(string=query_text)
nvidia_eps_query = (
    chunks_t.order_by(sim, asc=False)
    .select(similarity=sim, text=chunks_t.text)
    .limit(5)
)
nvidia_eps_query.collect()


# %%NBQA-CELL-SEPe2a9c4
# A @query is essentially a reusable, parameterized query that is attached to a table (or view),
# which is a modular way of getting data from that table.


@pxt.query
def top_k(query_text: str):
    sim = chunks_t.text.similarity(string=query_text)
    return (
        chunks_t.order_by(sim, asc=False)
        .select(chunks_t.text, sim=sim)
        .limit(5)
    )


# Now add a computed column to `queries_t`, calling the query
# `top_k` that we just defined.
queries_t.add_computed_column(question_context=top_k(queries_t.Question))


# %%NBQA-CELL-SEPe2a9c4
queries_t


# %%NBQA-CELL-SEPe2a9c4
queries_t.select(queries_t.question_context).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Define a UDF to create an LLM prompt given a top-k list of
# context chunks and a question.
@pxt.udf
def create_prompt(top_k_list: list[dict], question: str) -> str:
    concat_top_k = '\n\n'.join(
        elt['text'] for elt in reversed(top_k_list)
    )
    return f"""
    PASSAGES:

    {concat_top_k}

    QUESTION:

    {question}"""


# %%NBQA-CELL-SEPe2a9c4
queries_t.add_computed_column(
    prompt=create_prompt(queries_t.question_context, queries_t.Question)
)


# %%NBQA-CELL-SEPe2a9c4
queries_t


# %%NBQA-CELL-SEPe2a9c4
queries_t.select(queries_t.prompt).head(1)


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import openai

# Assemble the prompt and instructions into OpenAI's message format
messages = [
    {
        'role': 'system',
        'content': 'Please read the following passages and answer the question based on their contents.',
    },
    {'role': 'user', 'content': queries_t.prompt},
]

# Add a computed column that calls OpenAI
queries_t.add_computed_column(
    response=openai.chat_completions(
        model='gpt-4o-mini', messages=messages
    )
)


# %%NBQA-CELL-SEPe2a9c4
queries_t.add_computed_column(
    answer=queries_t.response.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
queries_t


# %%NBQA-CELL-SEPe2a9c4
queries_t.select(
    queries_t.Question, queries_t.correct_answer, queries_t.answer
).show()


# %%NBQA-CELL-SEPe2a9c4
documents_t.insert({'document': p} for p in document_urls[3:])


# %%NBQA-CELL-SEPe2a9c4
documents_t.show()


# %%NBQA-CELL-SEPe2a9c4
nvidia_eps_query.collect()


# %%NBQA-CELL-SEPe2a9c4
queries_t.recompute_columns('question_context')


# %%NBQA-CELL-SEPe2a9c4
queries_t.select(
    queries_t.Question, queries_t.correct_answer, queries_t.answer
).show()
