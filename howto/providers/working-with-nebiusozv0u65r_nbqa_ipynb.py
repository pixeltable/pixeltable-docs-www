# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'NEBIUS_API_KEY' not in os.environ:
    os.environ['NEBIUS_API_KEY'] = getpass.getpass('Nebius API Key:')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'nebius_demo' directory and its contents, if it exists
pxt.drop_dir('nebius_demo', force=True)
pxt.create_dir('nebius_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import nebius

chat_t = pxt.create_table('nebius_demo/chat', {'input': pxt.String})

messages = [{'role': 'user', 'content': chat_t.input}]

chat_t.add_computed_column(
    output=nebius.chat_completions(
        messages=messages,
        model='Qwen/Qwen3-30B-A3B-Instruct-2507',
        model_kwargs={
            # Optional dict with parameters for the Nebius API
            'max_tokens': 300,
            'temperature': 0.7,
        },
    )
)
chat_t.add_computed_column(
    response=chat_t.output.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Start a conversation
chat_t.insert(
    [
        {'input': 'What is the capital of France?'},
        {'input': 'Explain quantum computing in one sentence.'},
    ]
)
chat_t.select(chat_t.input, chat_t.response).head()


# %%NBQA-CELL-SEPe2a9c4
emb_t = pxt.create_table('nebius_demo/embeddings', {'input': pxt.String})
emb_t.add_computed_column(
    embedding=nebius.embeddings(
        input=emb_t.input, model='Qwen/Qwen3-Embedding-8B'
    )
)


# %%NBQA-CELL-SEPe2a9c4
emb_t.insert(
    [
        {
            'input': 'Nebius Token Factory provides language and embedding models.'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
emb_t.head()


# %%NBQA-CELL-SEPe2a9c4
indexed = nebius.embeddings.using(
    model='Qwen/Qwen3-Embedding-8B', model_kwargs={'dimensions': 1024}
)
emb_t.add_embedding_index('input', embedding=indexed)


# %%NBQA-CELL-SEPe2a9c4
emb_t.insert([{'input': 'Another sentence for you to index.'}])


# %%NBQA-CELL-SEPe2a9c4
sim = emb_t.input.similarity(string='Indexing sentences is fun.')
emb_t.select(emb_t.input, sim=sim).order_by(sim, asc=False).collect()
