# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Create the directory and table
pxt.drop_dir('udf_demo', force=True)  # Ensure a clean slate for the demo
pxt.create_dir('udf_demo')
t = pxt.create_table('udf_demo/strings', {'input': pxt.String})

# Add some sample data
t.insert(
    [
        {'input': 'Hello, world!'},
        {'input': 'You can do a lot with Pixeltable UDFs.'},
    ]
)
t.show()


# %%NBQA-CELL-SEPe2a9c4
import numpy as np


def longest_word(sentence: str, strip_punctuation: bool = False) -> str:
    words = sentence.split()
    if (
        strip_punctuation
    ):  # Remove non-alphanumeric characters from each word
        words = [''.join(filter(str.isalnum, word)) for word in words]
    i = np.argmax([len(word) for word in words])
    return words[i]


# %%NBQA-CELL-SEPe2a9c4
longest_word("Let's check that it works.", strip_punctuation=True)


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def longest_word(sentence: str, strip_punctuation: bool = False) -> str:
    words = sentence.split()
    if (
        strip_punctuation
    ):  # Remove non-alphanumeric characters from each word
        words = [''.join(filter(str.isalnum, word)) for word in words]
    i = np.argmax([len(word) for word in words])
    return words[i]


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(longest_word=longest_word(t.input))
t.show()


# %%NBQA-CELL-SEPe2a9c4
t.insert([{'input': 'Pixeltable updates tables incrementally.'}])
t.show()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    longest_word_2=longest_word(t.input, strip_punctuation=True)
)
t.show()


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def longest_word(sentence: str, strip_punctuation: bool = False) -> str:
    words = sentence.split()
    if strip_punctuation:
        words = [
            word if word[-1].isalnum() else word[:-1] for word in words
        ]
    i = np.argmax([len(word) for word in words])
    return words[i]


# %%NBQA-CELL-SEPe2a9c4
t.insert([{'input': "Let's check that it still works."}])
t.show()


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    longest_word_3=longest_word(t.input, strip_punctuation=True)
)
t.show()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.func import Batch


@pxt.udf(batch_size=16)
def longest_word(
    sentences: Batch[str], strip_punctuation: bool = False
) -> Batch[str]:
    results = []
    for sentence in sentences:
        words = sentence.split()
        if strip_punctuation:
            words = [
                word if word[-1].isalnum() else word[:-1]
                for word in words
            ]
        i = np.argmax([len(word) for word in words])
        results.append(words[i])
    return results


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(
    longest_word_3_batched=longest_word(t.input, strip_punctuation=True)
)
t.show()


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

t = pxt.create_table('udf_demo/values', {'val': pxt.Int})
t.insert({'val': n} for n in range(50))


# %%NBQA-CELL-SEPe2a9c4
import pixeltable.functions as pxtf

t.select(pxtf.sum(t.val)).collect()


# %%NBQA-CELL-SEPe2a9c4
t.group_by(t.val // 10).order_by(t.val // 10).select(
    t.val // 10, pxtf.sum(t.val)
).collect()


# %%NBQA-CELL-SEPe2a9c4
@pxt.uda
class sum_of_squares(pxt.Aggregator):
    def __init__(self):
        # No data yet; initialize `cur_sum` to 0
        self.cur_sum = 0

    def update(self, val: int) -> None:
        # Update the value of `cur_sum` with the new datapoint
        self.cur_sum += val * val

    def value(self) -> int:
        # Retrieve the current value of `cur_sum`
        return self.cur_sum


# %%NBQA-CELL-SEPe2a9c4
t.select(sum_of_squares(t.val)).collect()


# %%NBQA-CELL-SEPe2a9c4
t.group_by(t.val // 10).order_by(t.val // 10).select(
    t.val // 10, sum_of_squares(t.val)
).collect()
