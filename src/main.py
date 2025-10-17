import logging
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv("./config/.env")  # load .env file

from BotCmd import set_command
from BotEvent import set_event_lister


# starting bot
def start(bot_name="ChatGPT"):
    logging.basicConfig(level=(logging.DEBUG if os.getenv('LOG_LEVEL') == "debug" else logging.INFO))  # set logging level
    handler = logging.FileHandler(filename='./config/bot.log', encoding='utf-8', mode='w')  # create log file handler
    logging.info(f"{bot_name} Discord Bot is starting... (v2.2.1)")

    # create intents
    intents = discord.Intents.default()

    client = commands.Bot(command_prefix="!", intents=intents)  # create bot
    set_event_lister(client, bot_name)  # set event listener
    set_command(client, bot_name)  # set command listener

    if os.getenv("DISCORD_TOKEN") is None or os.getenv("DISCORD_TOKEN") == "":
        raise RuntimeError("DISCORD_TOKEN Not Set!")
    client.run(os.getenv("DISCORD_TOKEN"), log_handler=handler, log_level=(logging.DEBUG if os.getenv('LOG_LEVEL') == "debug" else logging.INFO))  # run bot


# run bot
if __name__ == "__main__":
    start(os.getenv("BOT_NAME"))
