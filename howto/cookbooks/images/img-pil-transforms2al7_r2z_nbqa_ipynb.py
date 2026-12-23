# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Create a fresh directory (drop existing if present)
pxt.drop_dir('image_demo', force=True)
pxt.create_dir('image_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('image_demo/images', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000285.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000776.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000885.jpg'
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Preview the properties
t.select(t.image, t.image.height, t.image.width, t.image.mode).collect()


# %%NBQA-CELL-SEPe2a9c4
# Save as computed columns
t.add_computed_column(height=t.image.height)
t.add_computed_column(width=t.image.width)
t.add_computed_column(mode=t.image.mode)  # RGB, RGBA, L (grayscale), etc.


# %%NBQA-CELL-SEPe2a9c4
# View images with computed height, width, and mode columns
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Preview the resize operation
t.select(t.image, t.image.resize((224, 224))).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Save as computed column
t.add_computed_column(resized=t.image.resize((224, 224)))


# %%NBQA-CELL-SEPe2a9c4
# View images with resized column
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Preview the rotation
t.select(t.image, t.image.rotate(90)).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Save as computed column
t.add_computed_column(rotated=t.image.rotate(90))


# %%NBQA-CELL-SEPe2a9c4
# View images with rotated column
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Import PIL Image to access flip constants
from PIL import Image

# Preview both flip operations
t.select(
    t.image,
    t.image.transpose(Image.FLIP_TOP_BOTTOM),
    t.image.transpose(Image.FLIP_LEFT_RIGHT),
).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Flip vertically (top to bottom)
t.add_computed_column(flip_v=t.image.transpose(Image.FLIP_TOP_BOTTOM))

# Flip horizontally (left to right, mirror effect)
t.add_computed_column(flip_h=t.image.transpose(Image.FLIP_LEFT_RIGHT))


# %%NBQA-CELL-SEPe2a9c4
# View original and flipped versions side by side
t.select(t.image, t.flip_v, t.flip_h).collect()


# %%NBQA-CELL-SEPe2a9c4
# Preview the center crop
# Box format: (left, top, right, bottom)
t.select(
    t.image,
    t.image.crop(
        (
            t.image.width // 4,
            t.image.height // 4,
            3 * t.image.width // 4,
            3 * t.image.height // 4,
        )
    ),
).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Save as computed column
t.add_computed_column(
    center_crop=t.image.crop(
        (
            t.image.width // 4,
            t.image.height // 4,
            3 * t.image.width // 4,
            3 * t.image.height // 4,
        )
    )
)


# %%NBQA-CELL-SEPe2a9c4
# View center-cropped images
t.select(t.center_crop).collect()
