# test_logger.py
import logging
import os
from Xray.constant.training_pipeline import TIMESTAMP

LOG_FILE = f"{TIMESTAMP}.log"
logs_path = os.path.join(os.getcwd(), "logs", TIMESTAMP)
os.makedirs(logs_path, exist_ok=True)

LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logging.info("Logger test message — log file should be created.")
print("✅ Logging done. Check logs folder now.")
