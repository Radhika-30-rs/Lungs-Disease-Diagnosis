# Xray/logger.py
import logging
import os
from pathlib import Path
from Xray.constant.training_pipeline import TIMESTAMP
from datetime import datetime

# Base path of the project (parent of Xray folder)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to logs/<timestamp>/
logs_path = os.path.join(BASE_DIR, "..", "logs", TIMESTAMP)
os.makedirs(logs_path, exist_ok=True)

# Full file path: logs/<timestamp>/<timestamp>.log
LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE,f"{TIMESTAMP}.LOG")

# Configure logging
logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logging.info("✅ Logger configured successfully.")

