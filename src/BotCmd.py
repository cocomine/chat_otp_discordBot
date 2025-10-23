import logging

import discord
from discord import app_commands, Embed, Color
from discord.ext import commands
from pyotp import TOTP

import share_var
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
    async def ping(interaction: discord.Interaction):
        """
        Check bot latency
        :param interaction: Discord interaction
        """
        logging.info(f"{interaction.user} pinged {client.user}")
        await interaction.response.send_message(f"Pong! {round(client.latency * 1000)}ms", ephemeral=True)

    @tree.command(name="otp", description="Get Chat GPT One-Time Password")
    @app_commands.checks.cooldown(1,10, key=lambda i: (i.guild_id, i.user.id))
    @app_commands.guild_only()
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

                        # Determine embed color based on time remaining
                        color = Color.green() if time_remaining > 10 else (Color.orange() if time_remaining > 5 else Color.red())

                        # Create embed
                        embed = Embed(title=f"Chat GPT One-Time Password", color=color)
                        embed.add_field(name=' ', value=' ')
                        embed.description = "Enter this code to access Chat GPT services."
                        embed.add_field(name="Code", value=f"`{totp.now()}`", inline=False)
                        embed.add_field(name=' ', value=' ')
                        embed.set_footer(text=f"Valid for {time_remaining} seconds")

                        # Send OTP message
                        followup = await interaction.followup.send(ephemeral=True, embed=embed)

                        JobList.append((followup, totp)) # Add to JobList for updating
                        return

        # If no matching guild/channel found
        await interaction.followup.send(":x: This channel is not configured for OTP generation.", ephemeral=True)

    @otp.error
    async def on_otp_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
        if isinstance(error, app_commands.errors.CommandOnCooldown):
            await interaction.response.send_message(":x: "+str(error), ephemeral=True)
