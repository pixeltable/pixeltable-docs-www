# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions.huggingface import image_to_image

# Create a fresh directory (drop existing if present)
pxt.drop_dir('img2img_demo', force=True)
pxt.create_dir('img2img_demo')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'img2img_demo/images',
    {
        'image': pxt.Image,
        'prompt': pxt.String,
        'negative_prompt': pxt.String,
    },
)


# %%NBQA-CELL-SEPe2a9c4
t.insert(
    [
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000285.jpg',
            'prompt': 'oil painting style, vibrant colors, brushstrokes visible',
            'negative_prompt': 'blurry, low quality, bad anatomy',
        },
        {
            'image': 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images/000000000776.jpg',
            'prompt': 'watercolor painting, soft edges, artistic',
            'negative_prompt': 'blurry, low quality, bad anatomy',
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
# View original images and prompts
t.collect()


# %%NBQA-CELL-SEPe2a9c4
# Preview transformation on first image
t.select(
    t.image,
    t.prompt,
    image_to_image(
        t.image,
        t.prompt,
        model_id='stable-diffusion-v1-5/stable-diffusion-v1-5',
    ),
).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Preview with lower strength (more preservation of original)
t.select(
    t.image,
    t.prompt,
    t.negative_prompt,
    image_to_image(
        t.image,
        t.prompt,
        model_id='stable-diffusion-v1-5/stable-diffusion-v1-5',
        model_kwargs={
            'negative_prompt': t.negative_prompt,
            'strength': 0.5,
            'num_inference_steps': 30,
        },
    ),
).head(1)


# %%NBQA-CELL-SEPe2a9c4
# Save as computed column
t.add_computed_column(
    transformed=image_to_image(
        t.image,
        t.prompt,
        model_id='stable-diffusion-v1-5/stable-diffusion-v1-5',
        model_kwargs={
            'strength': 0.5,
            'num_inference_steps': 25,
            'negative_prompt': t.negative_prompt,
        },
    )
)


# %%NBQA-CELL-SEPe2a9c4
# View original and transformed images side by side
t.select(t.image, t.prompt, t.negative_prompt, t.transformed).collect()


# %%NBQA-CELL-SEPe2a9c4
# Add reproducible transformation
t.add_computed_column(
    transformed_seeded=image_to_image(
        t.image,
        t.prompt,
        model_id='stable-diffusion-v1-5/stable-diffusion-v1-5',
        seed=42,
        model_kwargs={
            'strength': 0.5,
            'negative_prompt': t.negative_prompt,
        },
    )
)


# %%NBQA-CELL-SEPe2a9c4
# View results
t.select(t.image, t.transformed_seeded).collect()
