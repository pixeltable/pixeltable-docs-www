# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Create a fresh directory (drop existing if present)
pxt.drop_dir('demo_project', force=True)
pxt.create_dir('demo_project')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('demo_project/lyrics', {'text': pxt.String})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {'text': 'Tumble out of bed and I stumble to the kitchen'},
        {'text': 'Pour myself a cup of ambition'},
        {'text': 'And yawn and stretch and try to come to life'},
        {'text': "Jump in the shower and the blood starts pumpin'"},
        {'text': "Out on the street, the traffic starts jumpin'"},
        {'text': 'With folks like me on the job from nine to five'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Test uppercase transformation on subset
t.select(t.text, uppercase=t.text.upper()).head(2)


# %%NBQA-CELL-SEPe2a9c4
# Confirm the transformation was only in memory—table unchanged
t.head(2)


# %%NBQA-CELL-SEPe2a9c4
# Apply to all rows (same expression)
t.add_computed_column(uppercase=t.text.upper())


# %%NBQA-CELL-SEPe2a9c4
# View text with uppercase column
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Define the expression once - no duplication
char_count_expr = t.text.len()

# Iterate: Test on subset
t.select(t.text, char_count=char_count_expr).head(2)


# %%NBQA-CELL-SEPe2a9c4
# Confirm the transformation was only in memory—table unchanged
t.head(2)


# %%NBQA-CELL-SEPe2a9c4
# Add: Use the SAME expression to persist
t.add_computed_column(char_count=char_count_expr)


# %%NBQA-CELL-SEPe2a9c4
# View text with char_count column
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Define a custom transformation
@pxt.udf
def word_count(text: str) -> int:
    return len(text.split())


# %%NBQA-CELL-SEPe2a9c4
# Iterate: Test UDF on subset
t.select(t.text, word_count=word_count(t.text)).head(2)


# %%NBQA-CELL-SEPe2a9c4
# Confirm the transformation was only in memory—table unchanged
t.head(2)


# %%NBQA-CELL-SEPe2a9c4
# Add: Apply to all rows (same expression)
t.add_computed_column(word_count=word_count(t.text))


# %%NBQA-CELL-SEPe2a9c4
# View text with word_count column
t.collect()


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.types import ColumnSpec

# Add a column with a comment and custom metadata
t.add_column(
    source=ColumnSpec(
        type=(pxt.String | None),
        comment='Original source URL or file path',
        custom_metadata={'added_by': 'data_team', 'version': 2},
    )
)

t.describe()
