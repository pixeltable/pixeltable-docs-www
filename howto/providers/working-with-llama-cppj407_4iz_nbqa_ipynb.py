# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import llama_cpp

pxt.drop_dir('llama_demo', force=True)
pxt.create_dir('llama_demo')

t = pxt.create_table('llama_demo/chat', {'input': pxt.String})


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column that uses llama.cpp for chat completion
# against the input.

messages = [
    {'role': 'system', 'content': 'You are a helpful assistant.'},
    {'role': 'user', 'content': t.input},
]

t.add_computed_column(
    result=llama_cpp.create_chat_completion(
        messages,
        repo_id='Qwen/Qwen2.5-0.5B-Instruct-GGUF',
        repo_filename='*q5_k_m.gguf',
    )
)

# Extract the output content from the JSON structure returned
# by llama_cpp.

t.add_computed_column(output=t.result.choices[0].message.content)


# %%NBQA-CELL-SEPe2a9c4
# Test with a simple question
t.insert(
    [
        {'input': 'What is the capital of France?'},
        {'input': 'What are some edible species of fish?'},
        {'input': 'Who are the most prominent classical composers?'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.input, t.output).collect()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    result_l3=llama_cpp.create_chat_completion(
        messages,
        repo_id='bartowski/Llama-3.2-1B-Instruct-GGUF',
        repo_filename='*Q5_K_M.gguf',
    )
)

t.add_computed_column(output_l3=t.result_l3.choices[0].message.content)

t.select(t.input, t.output, t.output_l3).collect()


# %%NBQA-CELL-SEPe2a9c4
messages_teacher = [
    {
        'role': 'system',
        'content': 'You are a patient school teacher. '
        'Explain concepts simply and clearly.',
    },
    {'role': 'user', 'content': t.input},
]

t.add_computed_column(
    result_teacher=llama_cpp.create_chat_completion(
        messages_teacher,
        repo_id='bartowski/Llama-3.2-1B-Instruct-GGUF',
        repo_filename='*Q5_K_M.gguf',
    )
)

t.add_computed_column(
    output_teacher=t.result_teacher.choices[0].message.content
)

t.select(t.input, t.output_teacher).collect()
