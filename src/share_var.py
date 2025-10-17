import os

loading_emoji = os.getenv('DISCORD_CUSTOM_LOADING_EMOJI') if (
            os.getenv('DISCORD_CUSTOM_LOADING_EMOJI') is not None or os.getenv(
        'DISCORD_CUSTOM_LOADING_EMOJI') != "") else "🔄"  # Loading emoji

