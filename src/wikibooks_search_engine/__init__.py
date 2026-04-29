import logging
from logging.config import fileConfig
from pathlib import Path

CONFIG_PATH = Path(__file__).parent / "config" / "logging_config.ini"

print(f"DEBUG: Looking for config at {CONFIG_PATH}")
print(f"DEBUG: Config exists? {CONFIG_PATH.exists()}")

try:
    fileConfig(CONFIG_PATH)
    print("DEBUG: Logging configured successfully")
except Exception as e:
    print(f"ERROR: Failed to configure logging: {e}")
    logging.basicConfig(level=logging.INFO)