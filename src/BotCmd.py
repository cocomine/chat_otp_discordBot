from datetime import datetime
import logging

import discord
import share_var
from discord.ext import commands
from pyotp import TOTP

from updateJob import JobList

logging = logging.getLogger(__name__)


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
            f"{interaction.user} requested OTP in {interaction.guild.name} "
            f"({interaction.guild.id}) channel {interaction.channel.name} ({interaction.channel.id})")
        await interaction.response.defer(ephemeral=True)

        for guild_config in share_var.config:
            # Check if guild ID matches
            if guild_config['guildID'] == interaction.guild.id:
                for channel_config in guild_config['otp']:
                    # Check if channel ID matches
                    if channel_config['channelID'] == interaction.channel.id:
                        # Generate TOTP
                        totp = TOTP(channel_config['otpSecret'])
                        time_remaining = round(totp.interval - discord.utils.utcnow().timestamp() % totp.interval)

                        # Send OTP message
                        followup = await interaction.followup.send(f"Chat GPT One-Time Password: `{totp.now()}` invalid in: {time_remaining}", ephemeral=True)

                        JobList.append((followup, totp)) # Add to JobList for updating
                        return

        # If no matching guild/channel found
        await interaction.followup.send("This channel is not configured for OTP generation.", ephemeral=True)

