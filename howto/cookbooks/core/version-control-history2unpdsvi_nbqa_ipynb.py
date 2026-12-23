# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.drop_dir('version_demo', force=True)
pxt.create_dir('version_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create table (version 0)
products = pxt.create_table(
    'version_demo/products',
    {'name': pxt.String, 'price': pxt.Float, 'category': pxt.String},
)


# %%NBQA-CELL-SEPe2a9c4
# Insert data (version 1)
products.insert(
    [
        {'name': 'Widget', 'price': 9.99, 'category': 'Tools'},
        {'name': 'Gadget', 'price': 24.99, 'category': 'Electronics'},
        {'name': 'Gizmo', 'price': 14.99, 'category': 'Electronics'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column (version 2 - schema change)
products.add_computed_column(price_with_tax=products.price * 1.08)


# %%NBQA-CELL-SEPe2a9c4
# Update some data (version 3)
products.update({'price': 19.99}, where=products.name == 'Widget')


# %%NBQA-CELL-SEPe2a9c4
# Insert more data (version 4)
products.insert(
    [{'name': 'Thingamajig', 'price': 49.99, 'category': 'Tools'}]
)


# %%NBQA-CELL-SEPe2a9c4
# View full history (most recent first)
products.history()


# %%NBQA-CELL-SEPe2a9c4
# View only the last 3 versions
products.history(n=3)


# %%NBQA-CELL-SEPe2a9c4
# Get version metadata as a list of dictionaries
versions = products.get_versions()

# Access specific version info
latest = versions[0]
latest['version'], latest['change_type'], latest['inserts']


# %%NBQA-CELL-SEPe2a9c4
# Get the table at version 1 (after initial insert, before computed column)
products_v1 = pxt.get_table('version_demo/products:1')

# This is a read-only view of the data at that point in time
products_v1.collect()


# %%NBQA-CELL-SEPe2a9c4
# Compare data at version 2 (after computed column added) vs version 1
# Note: version 1 doesn't have the price_with_tax column yet
products_v2 = pxt.get_table('version_demo/products:2')
products_v2.collect()


# %%NBQA-CELL-SEPe2a9c4
# Current state: 4 products
products.count()


# %%NBQA-CELL-SEPe2a9c4
# Revert the last insert (removes Thingamajig)
products.revert()
products.count()


# %%NBQA-CELL-SEPe2a9c4
# History now shows version 4 was reverted
products.history()


# %%NBQA-CELL-SEPe2a9c4
# Can revert multiple times (back to before the update)
products.revert()

# Check the Widget price is back to original
products.where(products.name == 'Widget').select(
    products.name, products.price
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a snapshot of the current state
snapshot_v1 = pxt.create_snapshot('version_demo/products_v1', products)

snapshot_v1.collect()


# %%NBQA-CELL-SEPe2a9c4
# Now make changes to the original table
products.insert(
    [{'name': 'Doohickey', 'price': 99.99, 'category': 'Premium'}]
)
products.update({'price': 29.99}, where=products.name == 'Gadget')

products.collect()


# %%NBQA-CELL-SEPe2a9c4
# Snapshot remains unchanged - still shows original data
snapshot_v1.collect()
