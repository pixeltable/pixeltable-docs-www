# %%NBQA-CELL-SEPe2a9c4
import os

if 'PARALLEL_API_KEY' in os.environ:
    print('Using the Search and Extract APIs of your Parallel account.')
else:
    print('No PARALLEL_API_KEY: using the free endpoint, in Fast mode.')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'parallel_demo' directory and its contents, if it exists
pxt.drop_dir('parallel_demo', force=True)
pxt.create_dir('parallel_demo')


# %%NBQA-CELL-SEPe2a9c4
import uuid
from pixeltable.functions import parallel

research_t = pxt.create_table(
    'parallel_demo.research',
    {'question': pxt.String, 'conversation': pxt.String},
)
research_t.add_computed_column(
    sources=parallel.search(
        research_t.question, session_id=research_t.conversation
    )
)


# %%NBQA-CELL-SEPe2a9c4
research_t.insert(
    [
        {
            'question': 'What is the Pixeltable Python library for?',
            'conversation': uuid.uuid4().hex,
        },
        {
            'question': 'Which file formats can Pixeltable index?',
            'conversation': uuid.uuid4().hex,
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
research_t.select(
    research_t.question,
    title=research_t.sources.results[0].title,
    url=research_t.sources.results[0].url,
).collect()


# %%NBQA-CELL-SEPe2a9c4
research_t.add_computed_column(
    top_page=parallel.extract(
        research_t.sources.results[0].url,
        objective=research_t.question,
        session_id=research_t.conversation,
    )
)


# %%NBQA-CELL-SEPe2a9c4
page = research_t.select(research_t.top_page).collect()['top_page'][0]
page['results'][0]['excerpts'][0][:400]


# %%NBQA-CELL-SEPe2a9c4
research_t.select(
    url=research_t.top_page.results[0].url,
    errors=research_t.top_page.errors,
).collect()


# %%NBQA-CELL-SEPe2a9c4
if 'PARALLEL_API_KEY' in os.environ:
    research_t.add_computed_column(
        docs_only=parallel.search(
            research_t.question,
            mode='advanced',
            max_results=3,
            source_policy={'include_domains': ['docs.pixeltable.com']},
        )
    )
    display(
        research_t.select(
            url=research_t.docs_only.results[0].url
        ).collect()
    )
else:
    print('These settings need PARALLEL_API_KEY; skipping.')
