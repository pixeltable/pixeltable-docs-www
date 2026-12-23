# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
import tempfile
from pathlib import Path
from pixeltable.io.sql import export_sql, import_sql

# Create a fresh directory
pxt.drop_dir('sql_export_demo', force=True)
pxt.create_dir('sql_export_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create a table with product data
products = pxt.create_table(
    'sql_export_demo/products',
    {
        'name': pxt.String,
        'price': pxt.Float,
        'in_stock': pxt.Bool,
        'metadata': pxt.Json,
    },
)


# %%NBQA-CELL-SEPe2a9c4
# Insert sample products
products.insert(
    [
        {
            'name': 'Wireless Mouse',
            'price': 29.99,
            'in_stock': True,
            'metadata': {'category': 'electronics', 'rating': 4.5},
        },
        {
            'name': 'USB-C Hub',
            'price': 49.99,
            'in_stock': False,
            'metadata': {'category': 'electronics', 'rating': 4.2},
        },
        {
            'name': 'Mechanical Keyboard',
            'price': 89.99,
            'in_stock': True,
            'metadata': {'category': 'electronics', 'rating': 4.8},
        },
        {
            'name': 'Monitor Stand',
            'price': 39.99,
            'in_stock': True,
            'metadata': {'category': 'accessories', 'rating': 4.0},
        },
        {
            'name': 'Webcam',
            'price': 59.99,
            'in_stock': False,
            'metadata': {'category': 'electronics', 'rating': 3.9},
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View the data
products.collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a SQLite database for this demo
db_path = Path(tempfile.mkdtemp()) / 'products.db'
connection_string = f'sqlite:///{db_path}'


# %%NBQA-CELL-SEPe2a9c4
# Export the full table
export_sql(products, 'products', db_connect_str=connection_string)


# %%NBQA-CELL-SEPe2a9c4
# Verify the export with SQLAlchemy
import sqlalchemy as sql

engine = sql.create_engine(connection_string)
with engine.connect() as conn:
    result = conn.execute(sql.text('SELECT * FROM products')).fetchall()

result


# %%NBQA-CELL-SEPe2a9c4
# Export only in-stock products
export_sql(
    products.where(products.in_stock == True),
    'in_stock_products',
    db_connect_str=connection_string,
)


# %%NBQA-CELL-SEPe2a9c4
# Verify filtered export
with engine.connect() as conn:
    result = conn.execute(
        sql.text('SELECT name, price FROM in_stock_products')
    ).fetchall()

result


# %%NBQA-CELL-SEPe2a9c4
# Re-import the exported products
sql_tbl = sql.Table('products', sql.MetaData(), autoload_with=engine)

with engine.connect() as conn:
    import_sql(
        selectable=sql_tbl,
        conn=conn,
        tbl_name='sql_export_demo/imported_products',
    )

reimported_tbl = pxt.get_table('sql_export_demo/imported_products')

reimported_tbl.collect()


# %%NBQA-CELL-SEPe2a9c4
# Re-import the exported products selecting only name and price, and overriding price type to Int (lossy cast)
with engine.connect() as conn:
    import_sql(
        selectable=sql.select(sql_tbl.c.name, sql_tbl.c.price),
        conn=conn,
        tbl_name='sql_export_demo/imported_products_lossy',
        schema_overrides={'price': pxt.Int},
    )

reimported_tbl = pxt.get_table('sql_export_demo/imported_products_lossy')
reimported_tbl.collect()


# %%NBQA-CELL-SEPe2a9c4
# Export only name and price columns
export_sql(
    products.select(products.name, products.price),
    'price_list',
    db_connect_str=connection_string,
)


# %%NBQA-CELL-SEPe2a9c4
# Export with renamed columns
export_sql(
    products.select(
        product_name=products.name, unit_price=products.price
    ),
    'renamed_columns',
    db_connect_str=connection_string,
)


# %%NBQA-CELL-SEPe2a9c4
# Verify column selection
inspector = sql.inspect(engine)
columns = [col['name'] for col in inspector.get_columns('price_list')]
columns


# %%NBQA-CELL-SEPe2a9c4
# Append new data to existing table
export_sql(
    products.where(products.price > 50),
    'products',
    db_connect_str=connection_string,
    if_exists='insert',
)


# %%NBQA-CELL-SEPe2a9c4
# Check row count after insert
with engine.connect() as conn:
    result = conn.execute(
        sql.text('SELECT COUNT(*) FROM products')
    ).fetchone()

f'Total rows after insert: {result[0]}'


# %%NBQA-CELL-SEPe2a9c4
# Replace with fresh data
export_sql(
    products.select(products.name, products.price),
    'products',
    db_connect_str=connection_string,
    if_exists='replace',
)


# %%NBQA-CELL-SEPe2a9c4
# Check that table was replaced
inspector = sql.inspect(engine)
columns = [col['name'] for col in inspector.get_columns('products')]

with engine.connect() as conn:
    row_count = conn.execute(
        sql.text('SELECT COUNT(*) FROM products')
    ).fetchone()[0]

f'Columns: {columns}, Row count: {row_count}'


# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

# Skip interactive sections in CI environments
SKIP_CLOUD_TESTS = os.environ.get('CI') or os.environ.get(
    'GITHUB_ACTIONS'
)

if not SKIP_CLOUD_TESTS:
    # Enter your TigerData credentials interactively
    tigerdata_host = input(
        'TigerData host (e.g., abc123.tsdb.cloud.timescale.com): '
    )
    tigerdata_port = input('TigerData port (e.g., 38963): ')
    tigerdata_user = input('TigerData username (e.g., tsdbadmin): ')
    tigerdata_password = getpass.getpass('TigerData password: ')
    tigerdata_dbname = input('TigerData database name (e.g., tsdb): ')

    # Build the connection string (use postgresql+psycopg:// for SQLAlchemy compatibility)
    tigerdata_connection = f'postgresql+psycopg://{tigerdata_user}:{tigerdata_password}@{tigerdata_host}:{tigerdata_port}/{tigerdata_dbname}?sslmode=require'
else:
    print('Skipping TigerData section (running in CI)')


# %%NBQA-CELL-SEPe2a9c4
if not SKIP_CLOUD_TESTS:
    # Export to TigerData
    export_sql(
        products,
        'pixeltable_products',
        db_connect_str=tigerdata_connection,
        if_exists='replace',
    )


# %%NBQA-CELL-SEPe2a9c4
if not SKIP_CLOUD_TESTS:
    # Verify the export in TigerData
    tigerdata_engine = sql.create_engine(tigerdata_connection)
    with tigerdata_engine.connect() as conn:
        result = conn.execute(
            sql.text('SELECT * FROM pixeltable_products')
        ).fetchall()
    result


# %%NBQA-CELL-SEPe2a9c4
if not SKIP_CLOUD_TESTS:
    # Enter your Snowflake credentials interactively
    snowflake_account = input(
        'Snowflake account identifier (e.g., WEZMMGC-AIB20064): '
    )
    snowflake_user = input('Snowflake username: ')
    snowflake_password = getpass.getpass('Snowflake password: ')
    snowflake_warehouse = input(
        'Snowflake warehouse (e.g., COMPUTE_WH): '
    )
    snowflake_database = input('Snowflake database: ')
    snowflake_schema = input('Snowflake schema (e.g., PUBLIC): ')

    # Build the connection string
    snowflake_connection = f'snowflake://{snowflake_user}:{snowflake_password}@{snowflake_account}/{snowflake_database}/{snowflake_schema}?warehouse={snowflake_warehouse}'
else:
    print('Skipping Snowflake section (running in CI)')


# %%NBQA-CELL-SEPe2a9c4
if not SKIP_CLOUD_TESTS:
    # Export to Snowflake (without JSON column)
    export_sql(
        products.select(products.name, products.price, products.in_stock),
        'PIXELTABLE_PRODUCTS',
        db_connect_str=snowflake_connection,
        if_exists='replace',
    )


# %%NBQA-CELL-SEPe2a9c4
if not SKIP_CLOUD_TESTS:
    # Verify the export in Snowflake
    snowflake_engine = sql.create_engine(snowflake_connection)
    with snowflake_engine.connect() as conn:
        result = conn.execute(
            sql.text('SELECT * FROM PIXELTABLE_PRODUCTS')
        ).fetchall()
    result


# %%NBQA-CELL-SEPe2a9c4
# Create a table with images
images = pxt.create_table(
    'sql_export_demo/images', {'image': pxt.Image, 'label': pxt.String}
)

# Add computed columns for metadata
images.add_computed_column(width=images.image.width)
images.add_computed_column(height=images.image.height)
images.add_computed_column(mode=images.image.mode)


# %%NBQA-CELL-SEPe2a9c4
# Insert sample images
base_url = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images'
images.insert(
    [
        {'image': f'{base_url}/000000000036.jpg', 'label': 'cat'},
        {'image': f'{base_url}/000000000090.jpg', 'label': 'scene'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Export metadata (not the image itself) to SQL
export_sql(
    images.select(images.label, images.width, images.height, images.mode),
    'image_metadata',
    db_connect_str=connection_string,  # or tigerdata_connection for cloud
)


# %%NBQA-CELL-SEPe2a9c4
# Verify the metadata export
with engine.connect() as conn:
    result = conn.execute(
        sql.text('SELECT * FROM image_metadata')
    ).fetchall()

result


# %%NBQA-CELL-SEPe2a9c4
# Export the image locations (fileurl), not the image bytes
export_sql(
    images.select(images.label, image=images.image.fileurl),
    'image_locations',
    db_connect_str=connection_string,
    if_exists='replace',
)

with engine.connect() as conn:
    locations = conn.execute(
        sql.text('SELECT label, image FROM image_locations')
    ).fetchall()

locations


# %%NBQA-CELL-SEPe2a9c4
src = sql.Table('image_locations', sql.MetaData(), autoload_with=engine)

# schema_overrides promotes the location strings back into a pxt.Image column on import
restored = import_sql(
    src,
    engine,
    'sql_export_demo/restored_images',
    schema_overrides={'image': pxt.Image},
)

restored.select(
    restored.label, restored.image, width=restored.image.width
).collect()
