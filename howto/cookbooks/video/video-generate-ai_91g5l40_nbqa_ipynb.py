# %%NBQA-CELL-SEPe2a9c4
import getpass
import os

# Gemini Omni needs the v1beta API; google-genai 3.0 defaults to v1
os.environ['GOOGLE_GENAI_API_VERSION'] = 'beta'

if 'GEMINI_API_KEY' not in os.environ:
    os.environ['GEMINI_API_KEY'] = getpass.getpass(
        'Google AI Studio API Key: '
    )


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
from pixeltable.functions import gemini

# Create a fresh directory
pxt.drop_dir('video_gen_demo', force=True)
pxt.create_dir('video_gen_demo')


# %%NBQA-CELL-SEPe2a9c4
# Create a table for text-to-video generation
videos = pxt.create_table(
    'video_gen_demo/text_to_video', {'prompt': pxt.String}
)

# Add computed column that generates videos
videos.add_computed_column(
    video=gemini.generate_video(
        videos.prompt,
        model='gemini-omni-1.1-flash',
        config={'aspect_ratio': '16:9', 'resolution': '720p'},
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Generate a video from a text prompt
videos.insert(
    [
        {
            'prompt': 'A serene mountain lake at sunrise with mist rising from the water'
        }
    ]
)

# View the result
videos.select(videos.prompt, videos.video).collect()


# %%NBQA-CELL-SEPe2a9c4
# Create a table for image-to-video generation
animated = pxt.create_table(
    'video_gen_demo/image_to_video',
    {'image': pxt.Image, 'description': pxt.String},
)

# Add computed column that animates images
animated.add_computed_column(
    video=gemini.generate_video(
        animated.description,
        images=[animated.image],
        model='gemini-omni-1.1-flash',
        config={'aspect_ratio': '9:16', 'resolution': '720p'},
    )
)


# %%NBQA-CELL-SEPe2a9c4
# Animate an image
base_url = 'https://raw.githubusercontent.com/pixeltable/pixeltable/main/docs/resources/images'

animated.insert(
    [
        {
            'image': f'{base_url}/000000000030.jpg',
            'description': 'Beach scene.',
        }
    ]
)

# View the animated result
animated.select(animated.image, animated.video).collect()
