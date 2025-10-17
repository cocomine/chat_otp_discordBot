import os

loading_emoji = os.getenv('DISCORD_CUSTOM_LOADING_EMOJI') if (
        os.getenv('DISCORD_CUSTOM_LOADING_EMOJI') is not None or os.getenv(
    'DISCORD_CUSTOM_LOADING_EMOJI') != "") else "🔄"  # Loading emoji

config = [{
    'guildID': 0,
    'otp': [{
        'channelID': 0,
        'otpSecret': ''
    }]
}]  # Shared variable to store configuration
