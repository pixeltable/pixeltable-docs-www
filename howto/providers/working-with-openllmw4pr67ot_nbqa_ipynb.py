# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'openllm_demo' directory and its contents, if it exists
pxt.drop_dir('openllm_demo', force=True)
pxt.create_dir('openllm_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import openllm

t = pxt.create_table('openllm_demo/chat', {'input': pxt.String})

msgs = [{'role': 'user', 'content': t.input}]
t.add_computed_column(output=openllm.responses(msgs, model='plus'))


# %%NBQA-CELL-SEPe2a9c4
# Parse the response text into a new column
t.add_computed_column(response=t.output.output[0].content[0].text)


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {'input': 'What is the capital of France? Answer in one word.'},
        {'input': 'Explain what a computed column is in one sentence.'},
    ]
)
t.select(t.input, t.response).show()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    chat_output=openllm.chat_completions(messages=msgs, model='plus')
)
t.add_computed_column(
    chat_response=t.chat_output.choices[0].message.content
)
t.select(t.input, t.chat_response).show()
