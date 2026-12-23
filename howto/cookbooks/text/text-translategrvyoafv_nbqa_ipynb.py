# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.openai import chat_completions

# Create a fresh directory
pxt.drop_dir('translate_demo', force=True)
pxt.create_dir('translate_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table for content
content = pxt.create_table(
    'translate_demo/content', {'title': pxt.String, 'text_en': pxt.String}
)


# %%NBQA-CELL-SEPe2a9c4
# Add Spanish translation column
spanish_prompt = (
    'Translate the following text to Spanish. Return only the translation, no explanations:\n\n'
    + content.text_en
)

content.add_computed_column(
    response_es=chat_completions(
        messages=[{'role': 'user', 'content': spanish_prompt}],
        model='gpt-4o-mini',
    )
)
content.add_computed_column(
    text_es=content.response_es.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Add French translation column
french_prompt = (
    'Translate the following text to French. Return only the translation, no explanations:\n\n'
    + content.text_en
)

content.add_computed_column(
    response_fr=chat_completions(
        messages=[{'role': 'user', 'content': french_prompt}],
        model='gpt-4o-mini',
    )
)
content.add_computed_column(
    text_fr=content.response_fr.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Insert sample content
sample_content = [
    {
        'title': 'Welcome Message',
        'text_en': 'Welcome to our platform! We are excited to have you here.',
    },
    {
        'title': 'Product Description',
        'text_en': 'This lightweight laptop features a 14-inch display and all-day battery life.',
    },
    {
        'title': 'Support Article',
        'text_en': 'To reset your password, click the forgot password link on the login page.',
    },
]

content.insert(sample_content)


# %%NBQA-CELL-SEPe2a9c4
# View all translations
content.select(
    content.title, content.text_en, content.text_es, content.text_fr
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Pretty print one example
row = content.where(content.title == 'Welcome Message').collect()[0]
