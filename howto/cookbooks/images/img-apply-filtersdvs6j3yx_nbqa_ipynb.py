# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from PIL import ImageFilter

# Create a fresh directory (drop existing if present)
pxt.drop_dir('image_demo', force=True)
pxt.create_dir('image_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('image_demo/filters', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000090.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000106.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000285.jpg'
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def apply_blur(img: pxt.Image) -> pxt.Image:
    """Apply blur filter."""
    return img.filter(ImageFilter.BLUR)


@pxt.udf
def apply_sharpen(img: pxt.Image) -> pxt.Image:
    """Apply sharpen filter."""
    return img.filter(ImageFilter.SHARPEN)


@pxt.udf
def apply_find_edges(img: pxt.Image) -> pxt.Image:
    """Apply edge detection filter."""
    return img.filter(ImageFilter.FIND_EDGES)


@pxt.udf
def apply_edge_enhance(img: pxt.Image) -> pxt.Image:
    """Apply edge enhancement filter."""
    return img.filter(ImageFilter.EDGE_ENHANCE)


# %%NBQA-CELL-SEPe2a9c4
# Test blur and sharpen
t.select(t.image, apply_blur(t.image), apply_sharpen(t.image)).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Add filter columns
t.add_computed_column(blurred=apply_blur(t.image))
t.add_computed_column(sharpened=apply_sharpen(t.image))
t.add_computed_column(edges=apply_find_edges(t.image))
t.add_computed_column(edge_enhanced=apply_edge_enhance(t.image))


# %%NBQA-CELL-SEPe2a9c4
# Compare blur and sharpen
t.select(t.image, t.blurred, t.sharpened).collect()


# %%NBQA-CELL-SEPe2a9c4
# Compare edge detection filters
t.select(t.image, t.edges, t.edge_enhanced).collect()
