import logging

import discord
from discord.ext import tasks, commands
from pyotp import TOTP

logging = logging.getLogger(__name__)
JobList = [] # A list to hold jobs

class Job(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.updateTask.start()
        logging.info("Job started")

    def updateTask_unload(self):
        self.updateTask.cancel()

    @tasks.loop(seconds=1)
    async def updateTask(self):
        for job in JobList:
            followup: discord.WebhookMessage
            totp: TOTP
            followup, totp = job

            # Calculate time remaining for OTP validity
            time_remaining = round(totp.interval - discord.utils.utcnow().timestamp() % totp.interval)

            # Update the OTP message
            try:
                await followup.edit(content=f"Chat GPT One-Time Password: `{totp.now()}` invalid in: {time_remaining}s")
            except Exception as e:
                logging.error(f"Failed to update OTP message: {e}")
                JobList.remove(job)

            # If OTP has expired, remove job from list
            if time_remaining <= 1:
                JobList.remove(job)
                await followup.edit(content="Chat GPT One-Time Password has expired.")
                continue


    @updateTask.before_loop
    async def before_updateTask(self):
        await self.bot.wait_until_ready()
