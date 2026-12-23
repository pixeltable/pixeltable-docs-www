# %%NBQA-CELL-SEPe2a9c4
import os
import pixeltable as pxt

# Set in Python (current process only)
# os.environ['OPENAI_API_KEY'] = 'sk-...'

# Check if a key is set
'OPENAI_API_KEY' in os.environ


# %%NBQA-CELL-SEPe2a9c4
# Check config file location
home_dir = pxt.home()  # Usually ~/.pixeltable
config_file = home_dir / 'config.toml'
print(config_file)
config_file.exists()


# %%NBQA-CELL-SEPe2a9c4
import getpass

# Uncomment to use interactively:
# if 'OPENAI_API_KEY' not in os.environ:
#     os.environ['OPENAI_API_KEY'] = getpass.getpass('OpenAI API Key: ')

# Check which API keys are available
services = [
    'OPENAI_API_KEY',
    'ANTHROPIC_API_KEY',
    'GOOGLE_API_KEY',
    'MISTRAL_API_KEY',
]
for svc in services:
    status = '✓' if svc in os.environ else '✗'
    print(f'{status} {svc}')
