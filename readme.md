# Chat OTP Discord Bot

A Discord bot that generates and displays Time-based One-Time Passwords (TOTP) in a specific channel.

## Features

*   Generates and displays TOTP codes.
*   Automatically updates the TOTP code every 30 seconds.
*   Configurable for multiple guilds and channels.
*   Easy to set up and run using Docker.

## Getting Started

### Prerequisites

*   Python 3.11+
*   Docker (optional)

### Installation

1.  Clone the repository.
2.  Install the dependencies using `uv`:
    ```bash
    uv sync --locked
    ```

### Configuration

1.  Create a `.env` file in the `config` directory.
2.  Add the following environment variables to the `.env` file:
    *   `DISCORD_TOKEN`: Your Discord bot token.
    *   `BOT_NAME`: The name of your bot.
    *   `DISCORD_CUSTOM_LOADING_EMOJI`: (Optional) A custom emoji to use for loading messages.
3.  Configure the `config/config.json` file with your guild and channel IDs, and the OTP secrets.

    ```json
    [
      {
        "guildID": 1142080157029511189,
        "otp": [
          {
            "channelID": 1142080157700603917,
            "otpSecret": "JBSWY3DPEHPK3PXP"
          },
          {
            "channelID": 1299763400674508861,
            "otpSecret": "KZMFYTLFOI======"
          }
        ]
      }
    ]
    ```

## Usage

1.  Run the bot:
    ```bash
    uv run main.py
    ```
2.  The bot will automatically start generating and displaying TOTP codes in the configured channels.

## Docker

### Build the Docker image

```bash
docker build -t chat-otp .
```

### Run the Docker container

```bash
docker run -d -v /path/to/your/config:/app/config --env-file ./config/.env chat-otp
```

### Docker Compose

1.  Rename `docker-compose-template.yml` to `docker-compose.yml`.
2.  Update the `volumes` and `environment` sections in the `docker-compose.yml` file.
3.  Run `docker-compose up -d`.

