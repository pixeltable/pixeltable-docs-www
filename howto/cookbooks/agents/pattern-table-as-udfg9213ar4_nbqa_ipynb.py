# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'OPENAI_API_KEY' not in os.environ:
    os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.openai import chat_completions

# Create a fresh directory
pxt.drop_dir('table_udf_demo', force=True)
pxt.create_dir('table_udf_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create the agent table with input column
summarizer = pxt.create_table(
    'table_udf_demo/summarizer', {'text': pxt.String}
)


# %%NBQA-CELL-SEPe2a9c4
# Add the LLM call as a computed column
summarizer.add_computed_column(
    response=chat_completions(
        messages=[
            {
                'role': 'user',
                'content': 'Summarize this in one sentence:\n\n'
                + summarizer.text,
            }
        ],
        model='gpt-4o-mini',
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Extract the summary text
summarizer.add_computed_column(
    summary=summarizer.response.choices[0].message.content
)


# %%NBQA-CELL-SEPe2a9c4
# Convert the summarizer table into a callable UDF
summarize = pxt.udf(summarizer, return_value=summarizer.summary)


# %%NBQA-CELL-SEPe2a9c4
# Create a table that uses the summarizer
articles = pxt.create_table(
    'table_udf_demo/articles',
    {'title': pxt.String, 'content': pxt.String},
)


# %%NBQA-CELL-SEPe2a9c4
# Add the table UDF as a computed column
articles.add_computed_column(summary=summarize(text=articles.content))


# %%NBQA-CELL-SEPe2a9c4
# Insert articles - summaries are generated automatically
articles.insert(
    [
        {
            'title': 'Climate Report',
            'content': 'Global temperatures rose by 1.2 degrees Celsius above pre-industrial levels last year, marking the hottest year on record. Scientists attribute this to continued greenhouse gas emissions and a strong El Nino pattern. The report calls for immediate action to reduce carbon emissions.',
        },
        {
            'title': 'Tech Merger',
            'content': 'Two major semiconductor companies announced a merger valued at $50 billion. The combined entity will control 30% of the global chip market. Regulators in multiple countries will review the deal over the next 18 months.',
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View results
articles.select(articles.title, articles.summary).collect()
