# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from PIL import Image, ImageDraw, ImageFont

# Create a fresh directory (drop existing if present)
pxt.drop_dir('image_demo', force=True)
pxt.create_dir('image_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('image_demo/watermarks', {'image': pxt.Image})


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000049.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000036.jpg'
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000090.jpg'
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def add_watermark(img: Image.Image, text: str) -> Image.Image:
    """Add a watermark to bottom-right corner."""
    img = img.copy().convert('RGBA')
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Draw white text in bottom-right corner
    font = ImageFont.load_default(size=40)
    position = (img.width - 150, img.height - 60)
    draw.text(position, text, font=font, fill=(255, 255, 255, 200))

    result = Image.alpha_composite(img, overlay)
    return result.convert('RGB')


# %%NBQA-CELL-SEPe2a9c4
# Test on first image
t.select(t.image, add_watermark(t.image, '© 2024')).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Add watermark to all images
t.add_computed_column(watermarked=add_watermark(t.image, '© 2024'))


# %%NBQA-CELL-SEPe2a9c4
# View all results
t.collect()
