# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

if 'FAL_API_KEY' not in os.environ:
    os.environ['FAL_API_KEY'] = getpass.getpass('fal.ai API Key: ')


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

# Remove the 'fal_demo' directory and its contents, if it exists
pxt.drop_dir('fal_demo', force=True)
pxt.create_dir('fal_demo')


# %%NBQA-CELL-SEPe2a9c4
from pixeltable.functions import fal

# Create a table for image generation
t = pxt.create_table('fal_demo/images', {'prompt': pxt.String})

# Add a computed column that calls the FLUX Schnell model
t.add_computed_column(
    response=fal.run(
        input={'prompt': t.prompt}, app='fal-ai/flux/schnell'
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a few prompts
t.insert(
    [
        {
            'prompt': 'A serene mountain landscape at sunset with a crystal clear lake'
        },
        {
            'prompt': 'A friendly robot teaching a class of kittens to code'
        },
        {'prompt': 'An underwater city with bioluminescent architecture'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
t.select(t.prompt, t.response).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Add a computed column to extract the image URL and convert it to an Image type
t.add_computed_column(
    image=t.response['images'][0]['url'].astype(pxt.Image)
)

# Display the prompts and images
t.select(t.prompt, t.image).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a table with more parameters
params_t = pxt.create_table(
    'fal_demo/params_images',
    {'prompt': pxt.String, 'steps': pxt.Int, 'seed': pxt.Int},
)

# Add a computed column with more parameters
params_t.add_computed_column(
    response=fal.run(
        input={
            'prompt': params_t.prompt,
            'image_size': 'square_hd',  # 1024x1024
            'num_inference_steps': params_t.steps,
            'seed': params_t.seed,
        },
        app='fal-ai/flux/schnell',
    )
)

# Extract the image
params_t.add_computed_column(
    image=params_t.response['images'][0]['url'].astype(pxt.Image)
)


# %%NBQA-CELL-SEPe2a9c4
# Insert prompts with different parameters
params_t.insert(
    [
        {
            'prompt': 'A majestic lion in a savanna at golden hour, photorealistic',
            'steps': 4,
            'seed': 42,
        },
        {
            'prompt': 'A futuristic cityscape with flying cars and neon lights',
            'steps': 8,
            'seed': 7,
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Display the results
params_t.select(params_t.prompt, params_t.image).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for multiple image generation
multi_t = pxt.create_table(
    'fal_demo/multi_images', {'prompt': pxt.String}
)

# Generate 3 variations of each prompt
multi_t.add_computed_column(
    response=fal.run(
        input={'prompt': multi_t.prompt, 'num_images': 3},
        app='fal-ai/flux/schnell',
    )
)

# Extract the first image (you could create columns for all three)
multi_t.add_computed_column(
    image_1=multi_t.response['images'][0]['url'].astype(pxt.Image)
)
multi_t.add_computed_column(
    image_2=multi_t.response['images'][1]['url'].astype(pxt.Image)
)
multi_t.add_computed_column(
    image_3=multi_t.response['images'][2]['url'].astype(pxt.Image)
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a prompt
multi_t.insert(
    [{'prompt': 'A steampunk mechanical butterfly on a brass flower'}]
)


# %%NBQA-CELL-SEPe2a9c4
# Display all three variations
multi_t.select(multi_t.image_1, multi_t.image_2, multi_t.image_3).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a table using FLUX Dev
dev_t = pxt.create_table('fal_demo/flux_dev', {'prompt': pxt.String})

# Use FLUX Dev model for higher quality
dev_t.add_computed_column(
    response=fal.run(
        input={'prompt': dev_t.prompt}, app='fal-ai/flux/dev'
    )
)

dev_t.add_computed_column(
    image=dev_t.response['images'][0]['url'].astype(pxt.Image)
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a prompt (note: FLUX Dev may take longer but produces higher quality results)
dev_t.insert(
    [
        {
            'prompt': 'A highly detailed oil painting of a wizard casting a spell in an ancient library'
        }
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# Display the result
dev_t.select(dev_t.prompt, dev_t.image).head()


# %%NBQA-CELL-SEPe2a9c4
# Create a batch processing table
batch_t = pxt.create_table(
    'fal_demo/batch', {'category': pxt.String, 'description': pxt.String}
)

# Create a prompt by combining category and description
batch_t.add_computed_column(
    prompt=pxt.functions.string.format(
        'A {} that is {}', batch_t.category, batch_t.description
    )
)

# Generate images
batch_t.add_computed_column(
    response=fal.run(
        input={'prompt': batch_t.prompt}, app='fal-ai/flux/schnell'
    )
)

batch_t.add_computed_column(
    image=batch_t.response['images'][0]['url'].astype(pxt.Image)
)


# %%NBQA-CELL-SEPe2a9c4
# Insert a batch of prompts
batch_t.insert(
    [
        {'category': 'landscape', 'description': 'peaceful and zen-like'},
        {
            'category': 'portrait',
            'description': 'mysterious and ethereal',
        },
        {
            'category': 'abstract art',
            'description': 'colorful and energetic',
        },
        {
            'category': 'architecture',
            'description': 'modern and minimalist',
        },
        {'category': 'animal', 'description': 'cute and fluffy'},
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View all results
batch_t.select(
    batch_t.category, batch_t.description, batch_t.image
).show()
