# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import vllm

pxt.drop_dir('vllm_demo', force=True)
pxt.create_dir('vllm_demo')

t = pxt.create_table('vllm_demo/chat', {'input': pxt.String})


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column that uses vLLM for chat completion
# against the input.

messages = [
    {'role': 'system', 'content': 'You are a helpful assistant.'},
    {'role': 'user', 'content': t.input},
]

t.add_computed_column(
    result=vllm.chat_completions(
        messages, model='Qwen/Qwen2.5-0.5B-Instruct'
    )
)

# Extract the output content from the native vLLM response.

t.add_computed_column(output=t.result.outputs[0].text)


# %%NBQA-CELL-SEPe2a9c4
# Test with a few questions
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
    result_qwen15=vllm.chat_completions(
        messages, model='Qwen/Qwen2.5-1.5B-Instruct'
    )
)

t.add_computed_column(output_qwen15=t.result_qwen15.outputs[0].text)

t.select(t.input, t.output, t.output_qwen15).collect()


# %%NBQA-CELL-SEPe2a9c4
messages_teacher = [
    {
        'role': 'system',
        'content': 'You are a patient school teacher. Explain concepts simply and clearly.',
    },
    {'role': 'user', 'content': t.input},
]

t.add_computed_column(
    result_teacher=vllm.chat_completions(
        messages_teacher,
        model='Qwen/Qwen2.5-0.5B-Instruct',
        sampling_params={
            'max_tokens': 256,
            'temperature': 0.7,
            'top_p': 0.9,
        },
    )
)

t.add_computed_column(output_teacher=t.result_teacher.outputs[0].text)

t.select(t.input, t.output_teacher).collect()


# %%NBQA-CELL-SEPe2a9c4
gen_t = pxt.create_table('vllm_demo/generation', {'prompt': pxt.String})

gen_t.add_computed_column(
    result=vllm.generate(
        gen_t.prompt,
        model='Qwen/Qwen2.5-0.5B-Instruct',
        sampling_params={'max_tokens': 100},
    )
)

gen_t.add_computed_column(output=gen_t.result.outputs[0].text)

gen_t.insert(
    [
        {'prompt': 'The capital of France is'},
        {'prompt': 'Once upon a time, there was a'},
    ]
)

gen_t.select(gen_t.prompt, gen_t.output).collect()
