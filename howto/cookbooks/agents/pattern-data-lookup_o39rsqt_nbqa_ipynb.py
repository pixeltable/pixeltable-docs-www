# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Create a fresh directory
pxt.drop_dir('lookup_demo', force=True)
pxt.create_dir('lookup_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create a product catalog
products = pxt.create_table(
    'lookup_demo/products',
    {
        'sku': pxt.String,
        'name': pxt.String,
        'price': pxt.Float,
        'category': pxt.String,
    },
)

products.insert(
    [
        {
            'sku': 'LAPTOP-001',
            'name': 'MacBook Pro 14"',
            'price': 1999.00,
            'category': 'electronics',
        },
        {
            'sku': 'LAPTOP-002',
            'name': 'ThinkPad X1',
            'price': 1499.00,
            'category': 'electronics',
        },
        {
            'sku': 'PHONE-001',
            'name': 'iPhone 15 Pro',
            'price': 999.00,
            'category': 'electronics',
        },
        {
            'sku': 'CHAIR-001',
            'name': 'Ergonomic Office Chair',
            'price': 449.00,
            'category': 'furniture',
        },
        {
            'sku': 'DESK-001',
            'name': 'Standing Desk',
            'price': 699.00,
            'category': 'furniture',
        },
    ]
)

products.collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a lookup function that searches by SKU
get_product = pxt.retrieval_udf(
    products,
    name='get_product',
    description='Look up a product by its SKU code',
    parameters=['sku'],  # Only use SKU as the lookup key
    limit=1,  # Return at most 1 result
)
# Check the function signature


# %%NBQA-CELL-SEPe2a9c4
# Look up a product by SKU
result = products.select(get_product(sku='LAPTOP-001')).limit(1).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a category lookup (returns multiple products)
get_by_category = pxt.retrieval_udf(
    products,
    name='get_by_category',
    description='Get all products in a category',
    parameters=['category'],
    limit=10,  # Return up to 10 products
)

# Find all electronics
products.select(get_by_category(category='electronics')).limit(
    1
).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create an orders table
orders = pxt.create_table(
    'lookup_demo/orders',
    {
        'order_id': pxt.String,
        'product_sku': pxt.String,
        'quantity': pxt.Int,
    },
)

orders.insert(
    [
        {
            'order_id': 'ORD-001',
            'product_sku': 'LAPTOP-001',
            'quantity': 2,
        },
        {
            'order_id': 'ORD-002',
            'product_sku': 'PHONE-001',
            'quantity': 1,
        },
        {
            'order_id': 'ORD-003',
            'product_sku': 'CHAIR-001',
            'quantity': 4,
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column that enriches orders with product details
orders.add_computed_column(
    product_info=get_product(sku=orders.product_sku)
)

# View enriched orders
orders.select(
    orders.order_id,
    orders.product_sku,
    orders.quantity,
    orders.product_info,
).collect()
