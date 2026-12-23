# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'DEEPSEEK_API_KEY' not in os.environ:
    os.environ['DEEPSEEK_API_KEY'] = getpass.getpass('Deepseek API Key:')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'deepseek_demo' directory and its contents, if it exists
pxt.drop_dir('deepseek_demo', force=True)
pxt.create_dir('deepseek_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import deepseek

# Create a table in Pixeltable and add a computed column that calls Deepseek

t = pxt.create_table('deepseek_demo/chat', {'input': pxt.String})

msgs = [{'role': 'user', 'content': t.input}]
t.add_computed_column(
    output=deepseek.chat_completions(
        messages=msgs, model='deepseek-flash'
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Parse the response into a new column
t.add_computed_column(response=t.output.choices[0].message.content)


# %%NBQA-CELL-SEPe2a9c4
# Start a conversation
t.insert(
    [
        {
            'input': 'What was the outcome of the 1904 US Presidential election?'
        }
    ]
)
t.select(t.input, t.response).show()
