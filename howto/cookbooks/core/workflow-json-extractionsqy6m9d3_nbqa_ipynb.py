# %%NBQA-CELL-SEPe2a9c4
hash(0xCE4041AF)

import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import openai

# Create a fresh directory
pxt.drop_dir('json_demo', force=True)
pxt.create_dir('json_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('json_demo/prompts', {'prompt': pxt.String})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {'prompt': 'What is the capital of France?'},
        {'prompt': 'Write a haiku about coding'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Add computed column for API response (returns full JSON)
t.add_computed_column(
    response=openai.chat_completions(
        messages=[{'role': 'user', 'content': t.prompt}],
        model='gpt-4o-mini',
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Extract just the text content
t.add_computed_column(text=t.response.choices[0].message.content)

# Extract token usage
t.add_computed_column(tokens=t.response.usage.total_tokens)


# %%NBQA-CELL-SEPe2a9c4
# View clean results
t.select(t.prompt, t.text, t.tokens).collect()
