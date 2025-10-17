import logging
import discord
import share_var
from discord.ext import commands

from updateJob import Job

logging = logging.getLogger(__name__)


# set event listener
def set_event_lister(client: commands.Bot, bot_name: str):
    """
    Set event listener
    :param client: Discord bot client
    :param bot_name: Bot name
    """

    @client.event
    async def setup_hook():
        """
        Setup hook
        """
        pass

    @client.event
    async def on_ready():
        """
        When bot is ready
        """
        logging.info(f'{client.user} has connected to Discord!')

        # 同步命令
        try:
            synced = await client.tree.sync()
            logging.info(f"Synced {len(synced)} commands")
            await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching,
                                                                   name=f"/otp Get OTP"))
        except Exception as e:
            logging.error(e)

        Job(client)  # start job

    # add into server
    @client.event
    async def on_guild_join(guild: discord.Guild):
        """
        When bot is added into server
        :param guild: Discord server(Guild) object
        """
        logging.info(f"Joined {guild.name} server. ({guild.id})")

    # remove from server
    @client.event
    async def on_guild_remove(guild: discord.Guild):
        """
        When bot is removed from server
        :param guild: Discord server(Guild) object
        """
        logging.info(f"Left {guild.name} server. ({guild.id})")

    @client.event
    async def on_guild_channel_delete(channel: discord.abc.GuildChannel):
        """
        When channel is deleted
        :param channel: Discord channel object
        """
        pass

    # when message is sent
    @client.event
    async def on_message(message: discord.Message):
        """
        When message is sent
        :param message: Discord message object
        """
        pass
