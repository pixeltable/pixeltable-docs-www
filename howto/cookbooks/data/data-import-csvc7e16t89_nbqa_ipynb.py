# %%NBQA-CELL-SEPe2a9c4
import pandas as pd
import pixeltable as pxt

# Create a fresh directory
pxt.drop_dir('import_demo', force=True)
pxt.create_dir('import_demo')


# %%NBQA-CELL-SEPe2a9c4
# Import CSV from URL
csv_url = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/world-population-data.csv'

population = pxt.create_table('import_demo/population', source=csv_url)


# %%NBQA-CELL-SEPe2a9c4
# View the imported data
population.head(5)


# %%NBQA-CELL-SEPe2a9c4
# Create a DataFrame
df = pd.DataFrame(
    {
        'name': ['Alice', 'Bob', 'Charlie'],
        'age': [25, 30, 35],
        'city': ['NYC', 'LA', 'Chicago'],
    }
)

# Create table and insert DataFrame
users = pxt.create_table(
    'import_demo/users',
    {'name': pxt.String, 'age': pxt.Int, 'city': pxt.String},
)
users.insert(df)


# %%NBQA-CELL-SEPe2a9c4
# View the data
users.collect()
