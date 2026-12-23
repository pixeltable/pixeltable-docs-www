# %%NBQA-CELL-SEPe2a9c4
import pandas as pd
import pixeltable as pxt
import tempfile
from pathlib import Path

# Create sample data
sample_data = pd.DataFrame(
    {
        'product_id': [1, 2, 3, 4, 5],
        'name': [
            'Widget A',
            'Widget B',
            'Gadget X',
            'Gadget Y',
            'Tool Z',
        ],
        'price': [29.99, 39.99, 149.99, 199.99, 79.99],
        'category': ['widgets', 'widgets', 'gadgets', 'gadgets', 'tools'],
        'in_stock': [True, False, True, True, False],
    }
)

# Save to temporary Parquet file
temp_dir = tempfile.mkdtemp()
parquet_path = Path(temp_dir) / 'products.parquet'
sample_data.to_parquet(parquet_path, index=False)
sample_data


# %%NBQA-CELL-SEPe2a9c4
# Create a fresh directory
pxt.drop_dir('parquet_demo', force=True)
pxt.create_dir('parquet_demo')


# %%NBQA-CELL-SEPe2a9c4
# Import Parquet file into a new table
products = pxt.create_table(
    'parquet_demo/products', source=str(parquet_path)
)


# %%NBQA-CELL-SEPe2a9c4
# View imported data
products.collect()


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column for discounted price
products.add_computed_column(sale_price=products.price * 0.9)


# %%NBQA-CELL-SEPe2a9c4
# View with computed column
products.select(
    products.name, products.price, products.sale_price
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Import with a primary key
products_pk = pxt.create_table(
    'parquet_demo/products_with_pk',
    source=str(parquet_path),
    primary_key='product_id',
)


# %%NBQA-CELL-SEPe2a9c4
# View the table
products_pk.collect()


# %%NBQA-CELL-SEPe2a9c4
# Export to Parquet (note: image columns require inline_images=True)
export_path = Path(temp_dir) / 'exported_products'

pxt.io.export_parquet(
    products.select(products.name, products.price, products.sale_price),
    parquet_path=export_path,
)


# %%NBQA-CELL-SEPe2a9c4
# Verify export by reading back
import pyarrow.parquet as pq

exported_table = pq.read_table(export_path)
exported_table.to_pandas()
