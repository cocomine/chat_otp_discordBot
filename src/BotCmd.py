from datetime import datetime
import logging

import discord
import share_var
from discord.ext import commands
from pyotp import TOTP


# set command listener
def set_command(client: commands.Bot, bot_name: str):
    """
    Set command listener
    :param client: Discord bot client
    :param bot_name: Bot name
    """

    tree = client.tree  # get command tree

    # ping command
    @tree.command(name="ping", description="Check bot latency")
    @commands.is_owner()
    @commands.bot_has_permissions(send_messages=True)
    async def ping(interaction: discord.Interaction):
        """
        Check bot latency
        :param interaction: Discord interaction
        """
        logging.info(f"{interaction.user} pinged {client.user}")
        await interaction.response.send_message(f"Pong! {round(client.latency * 1000)}ms", ephemeral=True)

    @tree.command(name="otp", description="Get Chat GPT One-Time Password")
    @commands.guild_only()
    @commands.bot_has_permissions(send_messages=True)
    @commands.cooldown(1, 5, commands.BucketType.user)
    async def otp(interaction: discord.Interaction):
        """
        Get Chat GPT One-Time Password
        :param interaction: Discord interaction
        """
        logging.info(
            f"{interaction.user} requested OTP in {interaction.guild.name} ({interaction.guild.id}) channel {interaction.channel.name} ({interaction.channel.id})")

        totp = TOTP('aadd')
        print(totp.timecode(datetime.now()))
        time_remaining = totp.interval - datetime.now().timestamp() % totp.interval
        print(time_remaining)

        await interaction.response.send_message(f"Chat GPT One-Time Password: `{totp.now()}` invalid in: {time_remaining}", ephemeral=True)
