# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# First we delete the `fundamentals` directory and all its contents (if
# it exists), in order to ensure a clean environment for the tutorial.
pxt.drop_dir('fundamentals', force=True)

# Now we create the directory.
pxt.create_dir('fundamentals')


# %%NBQA-CELL-SEPe2a9c4
films_t = pxt.create_table(
    'fundamentals/films',
    {'film_name': pxt.String, 'year': pxt.Int, 'revenue': pxt.Float},
)


# %%NBQA-CELL-SEPe2a9c4
films_t.insert(
    [
        {'film_name': 'Jurassic Park', 'year': 1993, 'revenue': 1037.5},
        {'film_name': 'Titanic', 'year': 1997, 'revenue': 2257.8},
        {
            'film_name': 'Avengers: Endgame',
            'year': 2019,
            'revenue': 2797.5,
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
films_t.insert(
    [{'film_name': 'Inside Out 2', 'year': 2024, 'revenue': 1462.7}]
)


# %%NBQA-CELL-SEPe2a9c4
films_t.collect()


# %%NBQA-CELL-SEPe2a9c4
films_t.where(films_t.revenue >= 2000.0).collect()


# %%NBQA-CELL-SEPe2a9c4
films_t.select(films_t.film_name, films_t.year).collect()


# %%NBQA-CELL-SEPe2a9c4
films_t.select(films_t['film_name'], films_t['year']).collect()


# %%NBQA-CELL-SEPe2a9c4
films_t.select(films_t.film_name, films_t.revenue * 1000).collect()


# %%NBQA-CELL-SEPe2a9c4
films_t.select(
    films_t.film_name, revenue_thousands=films_t.revenue * 1000
).collect()


# %%NBQA-CELL-SEPe2a9c4
hash(0xA30AEE12)
films_t.collect()  # Throws an exception now


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

films_t = pxt.get_table('fundamentals/films')
films_t.collect()


# %%NBQA-CELL-SEPe2a9c4
pxt.ls(path='fundamentals')


# %%NBQA-CELL-SEPe2a9c4
films_t.describe()


# %%NBQA-CELL-SEPe2a9c4
films_t


# %%NBQA-CELL-SEPe2a9c4
eq_t = pxt.create_table(
    'fundamentals/earthquakes',  # Name for the new table
    source='https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/earthquakes.csv',
    primary_key='id',  # Column 'id' is the primary key
    schema_overrides={
        'timestamp': pxt.Timestamp
    },  # Interpret column 3 as a timestamp
)


# %%NBQA-CELL-SEPe2a9c4
eq_t.limit(5).collect()


# %%NBQA-CELL-SEPe2a9c4
eq_t.head(5)


# %%NBQA-CELL-SEPe2a9c4
eq_t.tail(5)


# %%NBQA-CELL-SEPe2a9c4
eq_t.describe()


# %%NBQA-CELL-SEPe2a9c4
eq_t.count()  # Number of rows in the table


# %%NBQA-CELL-SEPe2a9c4
# 5 highest-magnitude earthquakes

eq_t.order_by(eq_t.magnitude, asc=False).limit(5).collect()


# %%NBQA-CELL-SEPe2a9c4
from datetime import datetime

# 5 highest-magnitude earthquakes in Q3 2023

eq_t.where(
    (eq_t.timestamp >= datetime(2023, 6, 1))
    & (eq_t.timestamp < datetime(2023, 10, 1))
).order_by(eq_t.magnitude, asc=False).limit(5).collect()


# %%NBQA-CELL-SEPe2a9c4
# Earthquakes with specific ids

eq_t.where(eq_t.id.isin([123, 456, 789])).collect()


# %%NBQA-CELL-SEPe2a9c4
# All earthquakes in the vicinity of Rainier

eq_t.where(eq_t.location.contains('Rainier')).collect()


# %%NBQA-CELL-SEPe2a9c4
# Min and max ids

eq_t.select(
    min=pxt.functions.min(eq_t.id), max=pxt.functions.max(eq_t.id)
).collect()


# %%NBQA-CELL-SEPe2a9c4
result = eq_t.limit(5).collect()
result[0]  # Get the first row of the results as a dict


# %%NBQA-CELL-SEPe2a9c4
result[
    'timestamp'
]  # Get a list of the `timestamp` field of all the rows that were queried


# %%NBQA-CELL-SEPe2a9c4
df = result.to_pandas()  # Convert the result set into a Pandas dataframe
df['magnitude'].describe()


# %%NBQA-CELL-SEPe2a9c4
df = eq_t.collect().to_pandas()
df['magnitude'].describe()


# %%NBQA-CELL-SEPe2a9c4
eq_t.add_column(note=(pxt.String | None))


# %%NBQA-CELL-SEPe2a9c4
eq_t.add_column(contact_email=(pxt.String | None))


# %%NBQA-CELL-SEPe2a9c4
eq_t.describe()


# %%NBQA-CELL-SEPe2a9c4
# Add a comment to records with IDs 123 and 127

(
    eq_t.where(eq_t.id.isin([121, 123])).update(
        {
            'note': 'Still investigating.',
            'contact_email': 'contact@pixeltable.com',
        }
    )
)


# %%NBQA-CELL-SEPe2a9c4
eq_t.where(eq_t.id >= 120).select(
    eq_t.id, eq_t.magnitude, eq_t.note, eq_t.contact_email
).head(5)


# %%NBQA-CELL-SEPe2a9c4
eq_t.update({'location': eq_t.location.replace('Washington', 'WA')})


# %%NBQA-CELL-SEPe2a9c4
eq_t.head(5)


# %%NBQA-CELL-SEPe2a9c4
updates = [
    {'id': 500, 'note': 'This is an example note.'},
    {'id': 501, 'note': 'This is a different note.'},
    {'id': 502, 'note': 'A third note, unrelated to the others.'},
]
eq_t.batch_update(updates)


# %%NBQA-CELL-SEPe2a9c4
eq_t.where(eq_t.id >= 500).select(
    eq_t.id, eq_t.magnitude, eq_t.note, eq_t.contact_email
).head(5)


# %%NBQA-CELL-SEPe2a9c4
# Delete all rows in 2024

eq_t.where(eq_t.timestamp >= datetime(2024, 1, 1)).delete()


# %%NBQA-CELL-SEPe2a9c4
eq_t.count()  # How many are left after deleting?


# %%NBQA-CELL-SEPe2a9c4
eq_t.delete()


# %%NBQA-CELL-SEPe2a9c4
eq_t.count()


# %%NBQA-CELL-SEPe2a9c4
pxt.ls('fundamentals')


# %%NBQA-CELL-SEPe2a9c4
eq_t.history()


# %%NBQA-CELL-SEPe2a9c4
eq_t.revert()


# %%NBQA-CELL-SEPe2a9c4
eq_t.count()


# %%NBQA-CELL-SEPe2a9c4
eq_t.revert()


# %%NBQA-CELL-SEPe2a9c4
eq_t.count()


# %%NBQA-CELL-SEPe2a9c4
# Add a new column of type `Image`
eq_t.add_column(map_image=(pxt.Image | None))
eq_t.describe()


# %%NBQA-CELL-SEPe2a9c4
# Update the row with id == 1002, adding an image to the `map_image` column

eq_t.where(eq_t.id == 1002).update(
    {
        'map_image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/port-townsend-map.jpeg'
    }
)


# %%NBQA-CELL-SEPe2a9c4
eq_t.where(eq_t.id >= 1000).select(
    eq_t.id, eq_t.magnitude, eq_t.location, eq_t.map_image
).head(5)


# %%NBQA-CELL-SEPe2a9c4
pxt.create_dir('fundamentals/subdir')
pxt.create_dir('fundamentals/subdir/subsubdir')
pxt.create_table(
    'fundamentals/subdir/subsubdir/my_table', {'my_col': pxt.String}
)


# %%NBQA-CELL-SEPe2a9c4
# Delete the `contact_email` column

eq_t.drop_column('contact_email')


# %%NBQA-CELL-SEPe2a9c4
eq_t.describe()


# %%NBQA-CELL-SEPe2a9c4
# Delete the entire table (cannot be reverted!)

pxt.drop_table('fundamentals/earthquakes')


# %%NBQA-CELL-SEPe2a9c4
# Delete the entire directory and all its contents, including any nested
# subdirectories (cannot be reverted)

pxt.drop_dir('fundamentals', force=True)
