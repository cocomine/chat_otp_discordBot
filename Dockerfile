FROM ghcr.io/astral-sh/uv:python3.10-bookworm-slim
LABEL authors="cocomine"
LABEL version="0.1.0"

ENV PYTHON_ENV=production
ENV DISCORD_TOKEN="(Your Discord token)"
ENV BOT_NAME="ChatOTP"
ENV DISCORD_CUSTOM_LOADING_EMOJI=""

# Add requirements
WORKDIR /app
ADD pyproject.toml /app
ADD uv.lock /app
RUN mkdir "config"
RUN uv sync --locked

# Add source code
ADD /src /app

# Add volume
VOLUME ["/app/config"]

# start-up command
ENTRYPOINT ["uv", "run", "main.py"]

