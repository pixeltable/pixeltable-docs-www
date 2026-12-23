# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from datasets import load_dataset

# Create a fresh directory
pxt.drop_dir('hf_demo', force=True)
pxt.create_dir('hf_demo')


# %%NBQA-CELL-SEPe2a9c4
# Load a small subset for demo (first 100 rows of rotten_tomatoes)
hf_dataset = load_dataset(
    'cornell-movie-review-data/rotten_tomatoes', split='train[:100]'
)


# %%NBQA-CELL-SEPe2a9c4
# Import into Pixeltable
reviews = pxt.create_table('hf_demo/reviews', source=hf_dataset)


# %%NBQA-CELL-SEPe2a9c4
# View imported data
reviews.head(5)


# %%NBQA-CELL-SEPe2a9c4
# Load dataset with multiple splits (small subset for demo)
hf_dataset_dict = load_dataset(
    'cornell-movie-review-data/rotten_tomatoes',
    split={'train': 'train[:50]', 'test': 'test[:50]'},
)


# %%NBQA-CELL-SEPe2a9c4
# Import each split separately for clarity
train_data = pxt.create_table(
    'hf_demo/reviews_train', source=hf_dataset_dict['train']
)
test_data = pxt.create_table(
    'hf_demo/reviews_test', source=hf_dataset_dict['test']
)


# %%NBQA-CELL-SEPe2a9c4
# View training data
train_data.head(5)


# %%NBQA-CELL-SEPe2a9c4
# View test data
test_data.head(3)


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column for text length
reviews.add_computed_column(text_length=reviews.text.len())


# %%NBQA-CELL-SEPe2a9c4
# View with computed column
reviews.select(reviews.text, reviews.label, reviews.text_length).head(5)
