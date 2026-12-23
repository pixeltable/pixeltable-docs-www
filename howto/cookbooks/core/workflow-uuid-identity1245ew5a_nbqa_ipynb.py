# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.uuid import uuid7

# Create a fresh directory
pxt.drop_dir('uuid_demo', force=True)
pxt.create_dir('uuid_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table with auto-generated UUID primary key
products = pxt.create_table(
    'uuid_demo/products',
    {
        'id': uuid7(),  # Auto-generates UUID for each row
        'name': pxt.String,
        'price': pxt.Float,
    },
    primary_key=['id'],
)


# %%NBQA-CELL-SEPe2a9c4
# Insert data - no need to provide 'id', it's auto-generated
products.insert(
    [
        {'name': 'Laptop', 'price': 999.99},
        {'name': 'Mouse', 'price': 29.99},
        {'name': 'Keyboard', 'price': 79.99},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View the data - each row has a unique UUID
products.collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table without a UUID column
orders = pxt.create_table(
    'uuid_demo/orders', {'customer': pxt.String, 'amount': pxt.Float}
)


# %%NBQA-CELL-SEPe2a9c4
# Insert some data
orders.insert(
    [
        {'customer': 'Alice', 'amount': 150.00},
        {'customer': 'Bob', 'amount': 75.50},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Add a UUID column to existing table
orders.add_computed_column(order_id=uuid7())


# %%NBQA-CELL-SEPe2a9c4
# View orders with their UUID column
orders.collect()
