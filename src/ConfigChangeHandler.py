from watchdog.events import FileSystemEventHandler
import logging
import json
import share_var

class ConfigChangeHandler(FileSystemEventHandler):
    """Handles reloading of config.json when it changes."""
    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith('config.json'):
            logging.info("config.json changed, reloading...")
            try:
                with open('./config/config.json', 'r', encoding='utf-8') as f:
                    share_var.config = json.load(f)
                logging.info("config.json reloaded successfully.")
            except (FileNotFoundError, json.JSONDecodeError) as e:
                logging.error(f"Error reloading config.json: {e}")
