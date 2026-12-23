# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENROUTER_API_KEY' not in os.environ:
    os.environ['OPENROUTER_API_KEY'] = getpass.getpass(
        'Enter your OpenRouter API key:'
    )


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'openrouter_demo' directory and its contents, if it exists
pxt.drop_dir('openrouter_demo', force=True)
pxt.create_dir('openrouter_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import openrouter

# Create a table in Pixeltable and add a computed column that calls OpenRouter
t = pxt.create_table('openrouter_demo/chat', {'input': pxt.String})

messages = [{'role': 'user', 'content': t.input}]

t.add_computed_column(
    output=openrouter.chat_completions(
        messages=messages,
        model='anthropic/claude-sonnet-5.5',
        model_kwargs={
            # Optional dict with parameters compatible with the model
            'max_tokens': 300,
            'temperature': 0.7,
        },
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Parse the response into a new column
t.add_computed_column(response=t.output.choices[0].message.content)


# %%NBQA-CELL-SEPe2a9c4
# Start a conversation
t.insert(
    [
        {'input': 'How many species of felids have been classified?'},
        {'input': 'Can you make me a coffee?'},
    ]
)
t.select(t.input, t.response).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a table to compare different models
compare_t = pxt.create_table(
    'openrouter_demo/compare_models', {'prompt': pxt.String}
)

messages = [{'role': 'user', 'content': compare_t.prompt}]

# Add responses from different models
compare_t.add_computed_column(
    claude=openrouter.chat_completions(
        messages=messages,
        model='anthropic/claude-sonnet-5.5',
        model_kwargs={'max_tokens': 150},
    )
    .choices[0]
    .message.content
)

compare_t.add_computed_column(
    gpt4=openrouter.chat_completions(
        messages=messages,
        model='openai/gpt-4o-mini',
        model_kwargs={'max_tokens': 150},
    )
    .choices[0]
    .message.content
)

compare_t.add_computed_column(
    llama=openrouter.chat_completions(
        messages=messages,
        model='meta-llama/llama-3.3-70b-instruct',
        model_kwargs={'max_tokens': 150},
    )
    .choices[0]
    .message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a prompt and compare responses
compare_t.insert(
    [{'prompt': 'Explain quantum entanglement in one sentence.'}]
)
compare_t.select(
    compare_t.prompt, compare_t.claude, compare_t.gpt4, compare_t.llama
).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a table with provider routing
routing_t = pxt.create_table(
    'openrouter_demo/routing', {'input': pxt.String}
)

messages = [{'role': 'user', 'content': routing_t.input}]
routing_t.add_computed_column(
    output=openrouter.chat_completions(
        messages=messages,
        model='anthropic/claude-sonnet-5.5',
        model_kwargs={'max_tokens': 300},
        # Specify provider preferences
        provider={
            'order': [
                'Anthropic',
                'OpenAI',
            ],  # Try Anthropic first, then OpenAI
            'allow_fallbacks': True,
        },
    )
)

routing_t.add_computed_column(
    response=routing_t.output.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
routing_t.insert([{'input': 'What are the primary colors?'}])
routing_t.select(routing_t.input, routing_t.response).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a table with transforms for long context optimization
transform_t = pxt.create_table(
    'openrouter_demo/transforms', {'long_context': pxt.String}
)

messages = [{'role': 'user', 'content': transform_t.long_context}]
transform_t.add_computed_column(
    output=openrouter.chat_completions(
        messages=messages,
        model='openai/gpt-4o-mini',
        model_kwargs={'max_tokens': 200},
        # Apply middle-out transform for better long context handling
        transforms=['middle-out'],
    )
)

transform_t.add_computed_column(
    response=transform_t.output.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Example with longer context
long_text = """
Artificial intelligence has transformed many industries. Machine learning algorithms
can now detect patterns in data that humans might miss. Deep learning has revolutionized
computer vision and natural language processing. The future of AI looks promising with
developments in areas like reinforcement learning and generative models.

Question: What are the main AI developments mentioned?
"""

transform_t.insert([{'long_context': long_text}])
transform_t.select(transform_t.response).head()
