# %%NBQA-CELL-SEPe2a9c4
import numpy as np
import pixeltable as pxt
from PIL import Image

# Create a fresh directory (drop existing if present)
pxt.drop_dir('image_demo', force=True)
pxt.create_dir('image_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('image_demo/gray', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000090.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000106.jpg'
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View loaded images
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Query: Preview the conversion
t.select(t.image, t.image.convert('L')).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Commit: Save as computed column (built-in PIL conversion - fast and good for most use cases)
t.add_computed_column(grayscale=t.image.convert('L'))


# %%NBQA-CELL-SEPe2a9c4
# View images with grayscale column
t.collect()


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def rgb_to_gray_accurate(img: Image.Image) -> Image.Image:
    """Convert RGB to grayscale with full gamma correction.

    Most accurate but slower. Gamma-decompresses, applies perceptual weights
    in linear space, then re-compresses for display.
    """
    rgb = np.array(img).astype(np.float32) / 255.0

    # Gamma decompress: make pixel values perceptually linear
    rgb_lin = ((rgb + 0.055) / 1.055) ** 2.4
    rgb_lin = np.where(rgb <= 0.04045, rgb / 12.92, rgb_lin)

    # Apply perceptual weights in linear space
    gray_lin = (
        0.2126 * rgb_lin[:, :, 0]
        + 0.7152 * rgb_lin[:, :, 1]
        + 0.0722 * rgb_lin[:, :, 2]
    )

    # Gamma compress: make values display-ready
    gray = 1.055 * gray_lin ** (1 / 2.4) - 0.055
    gray = np.where(gray_lin <= 0.0031308, 12.92 * gray_lin, gray)

    gray = (gray * 255).astype(np.uint8)
    return Image.fromarray(gray)


# %%NBQA-CELL-SEPe2a9c4
# Compare both methods on first image
t.select(t.image, t.grayscale, rgb_to_gray_accurate(t.image)).head(1)


# %%NBQA-CELL-SEPe2a9c4
t.add_computed_column(accurate=rgb_to_gray_accurate(t.image))


# %%NBQA-CELL-SEPe2a9c4
# View all results
t.collect()
