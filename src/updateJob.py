import asyncio
import logging

import discord
from discord import Color
from discord.ext import tasks, commands
from pyotp import TOTP

logging = logging.getLogger(__name__)
JobList = [] # A list to hold jobs

class Job(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.update_task.start()
        logging.info("Job started")

    def update_task_unload(self):
        self.update_task.cancel()

    @tasks.loop(seconds=1)
    async def update_task(self):
        task = []
        tmp = JobList.copy()  # Create a copy to avoid modification during iteration
        for job in tmp:
            followup: discord.WebhookMessage
            totp: TOTP
            followup, totp = job

            # Calculate time remaining for OTP validity
            time_remaining = round(totp.interval - discord.utils.utcnow().timestamp() % totp.interval)

            embed = followup.embeds[0]

            # Determine embed color based on time remaining
            color = Color.green() if time_remaining > 10 else (Color.orange() if time_remaining > 5 else Color.red())
            embed.colour = color
            try:

                if time_remaining <= 1:
                    # 如果 OTP 即将过期，则更新消息并从列表中移除任务
                    embed.set_field_at(1, name="Code", value="`------`", inline=False)
                    embed.set_footer(text="OTP has expired")
                    task.append(followup.edit(embed=embed))
                    JobList.remove(job)
                else:
                    # 否则，更新剩余时间
                    embed.set_footer(text=f"Valid for {time_remaining} seconds")
                    task.append(followup.edit(embed=embed))
            except discord.NotFound:
                # 如果消息被删除，只需将任务从列表中移除
                logging.warning("OTP message not found, removing job.")
                JobList.remove(job)
            except Exception as e:
                # 对于其他错误，记录错误并移除任务
                logging.error(f"Failed to update OTP message: {e}")
                if job in JobList: # 确保任务仍在列表中
                    JobList.remove(job)

        # 执行所有编辑任务
        if task:
            await asyncio.gather(*task)


    @update_task.before_loop
    async def before_updateTask(self):
        await self.bot.wait_until_ready()
