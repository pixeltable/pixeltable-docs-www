# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

# Set your BFL API key - get one from https://dashboard.bfl.ai
if 'BFL_API_KEY' not in os.environ:
    os.environ['BFL_API_KEY'] = getpass.getpass(
        'Enter your BFL API key: '
    )


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import bfl

# Create a directory for our examples
pxt.drop_dir('bfl_demo', force=True)
pxt.create_dir('bfl_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create a table for image generation
prompts_t = pxt.create_table(
    'bfl_demo.prompts',
    {'prompt': pxt.String, 'style': pxt.String},
    if_exists='replace',
)

# Add a computed column that generates images from prompts
prompts_t.add_computed_column(
    image=bfl.generate(
        prompts_t.prompt, model='flux-pro-1.1', width=1024, height=1024
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert some prompts to generate images
prompts_t.insert(
    [
        {
            'prompt': 'A majestic mountain landscape at golden hour, photorealistic',
            'style': 'landscape',
        },
        {
            'prompt': 'A futuristic city with flying cars and neon lights, cyberpunk style',
            'style': 'sci-fi',
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View the generated images
prompts_t.select(prompts_t.prompt, prompts_t.image).show()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for image editing
edit_t = pxt.create_table(
    'bfl_demo.edits',
    {'original': pxt.Image, 'edit_prompt': pxt.String},
    if_exists='replace',
)

# Add computed column for edited images
edit_t.add_computed_column(
    edited=bfl.edit(
        edit_t.edit_prompt, edit_t.original, model='flux-2-pro'
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert an image and edit prompt
# Replace with your own image URL or path
edit_t.insert(
    original='https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=1024&h=768&fit=crop',
    edit_prompt='Add a dramatic sunset with vibrant orange and purple colors',
)


# %%NBQA-CELL-SEPe2a9c4
# View original and edited images
edit_t.select(edit_t.original, edit_t.edited, edit_t.edit_prompt).show()


# %%NBQA-CELL-SEPe2a9c4
# Create a table with seed support
seed_t = pxt.create_table(
    'bfl_demo.seeded',
    {'prompt': pxt.String, 'seed': pxt.Int},
    if_exists='replace',
)

seed_t.add_computed_column(
    image=bfl.generate(
        seed_t.prompt,
        model='flux-pro-1.1',
        width=512,
        height=512,
        seed=seed_t.seed,
    )
)

# Same seed = same image
seed_t.insert(
    [
        {'prompt': 'A red rose in a crystal vase', 'seed': 42},
        {
            'prompt': 'A red rose in a crystal vase',
            'seed': 42,
        },  # Same result
        {
            'prompt': 'A red rose in a crystal vase',
            'seed': 123,
        },  # Different result
    ]
)


# %%NBQA-CELL-SEPe2a9c4
seed_t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for image expansion
expand_t = pxt.create_table(
    'bfl_demo.expanded',
    {'image': pxt.Image, 'expand_prompt': pxt.String},
    if_exists='replace',
)

# Add computed column to expand images horizontally
expand_t.add_computed_column(
    wide=bfl.expand(
        expand_t.expand_prompt,
        expand_t.image,
        left=256,  # Add 256 pixels to left
        right=256,  # Add 256 pixels to right
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert an image to expand - using a known small image
expand_t.insert(
    image='https://replicate.delivery/pbxt/HtGQBfA5TrqFYZBf0UL18NTqHrzt8UiSIsAkUuMHtjvFDO6p/overture-creations-5sI6fQgYIuo.png',
    expand_prompt='Continue the room interior with similar decor and lighting',
)


# %%NBQA-CELL-SEPe2a9c4
# View original and expanded images
expand_t.select(expand_t.image, expand_t.wide).show()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for inpainting
fill_t = pxt.create_table(
    'bfl_demo.filled',
    {'image': pxt.Image, 'mask': pxt.Image, 'fill_prompt': pxt.String},
    if_exists='replace',
)

# Add computed column to fill masked regions
fill_t.add_computed_column(
    filled=bfl.fill(
        fill_t.fill_prompt,
        fill_t.image,
        fill_t.mask,
        steps=50,
        guidance=30,
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert image and mask - the white area in the mask will be inpainted
fill_t.insert(
    image='https://replicate.delivery/pbxt/HtGQBfA5TrqFYZBf0UL18NTqHrzt8UiSIsAkUuMHtjvFDO6p/overture-creations-5sI6fQgYIuo.png',
    mask='https://replicate.delivery/pbxt/HtGQBqO9MtVbPm0G0K43nsvvjBB0E0PaWOhuNRrRBBT4ttbf/mask.png',
    fill_prompt='A fluffy golden retriever sitting on the couch',
)


# %%NBQA-CELL-SEPe2a9c4
# View original image, mask, and filled result
fill_t.select(fill_t.image, fill_t.mask, fill_t.filled).show()
