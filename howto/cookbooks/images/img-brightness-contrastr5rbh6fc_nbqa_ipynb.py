# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from PIL import ImageEnhance

# Create a fresh directory (drop existing if present)
pxt.drop_dir('image_demo', force=True)
pxt.create_dir('image_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('image_demo/enhancements', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000016.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000049.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg'
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def adjust_brightness(img: pxt.Image, factor: float) -> pxt.Image:
    """Adjust brightness. factor < 1 = darker, > 1 = brighter."""
    return ImageEnhance.Brightness(img).enhance(factor)


@pxt.udf
def adjust_contrast(img: pxt.Image, factor: float) -> pxt.Image:
    """Adjust contrast. factor < 1 = lower, > 1 = higher."""
    return ImageEnhance.Contrast(img).enhance(factor)


@pxt.udf
def adjust_saturation(img: pxt.Image, factor: float) -> pxt.Image:
    """Adjust saturation. factor < 1 = less saturated, > 1 = more saturated."""
    return ImageEnhance.Color(img).enhance(factor)


# %%NBQA-CELL-SEPe2a9c4
# Test brightness adjustments
t.select(
    t.image,
    adjust_brightness(t.image, 0.5),
    adjust_brightness(t.image, 1.5),
).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Brightness adjustments (1.0 = original)
t.add_computed_column(darker=adjust_brightness(t.image, 0.5))
t.add_computed_column(brighter=adjust_brightness(t.image, 1.5))

# Contrast adjustments
t.add_computed_column(low_contrast=adjust_contrast(t.image, 0.5))
t.add_computed_column(high_contrast=adjust_contrast(t.image, 2.0))

# Color saturation
t.add_computed_column(desaturated=adjust_saturation(t.image, 0.3))
t.add_computed_column(saturated=adjust_saturation(t.image, 2.0))


# %%NBQA-CELL-SEPe2a9c4
# Compare brightness levels
t.select(t.image, t.darker, t.brighter).collect()


# %%NBQA-CELL-SEPe2a9c4
# Compare contrast levels
t.select(t.image, t.low_contrast, t.high_contrast).collect()


# %%NBQA-CELL-SEPe2a9c4
# Compare saturation levels
t.select(t.image, t.desaturated, t.saturated).collect()
