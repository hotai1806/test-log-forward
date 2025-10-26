import time
import logging
from datetime import datetime

# Configure logger to print to stdout
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

if __name__ == "__main__":
    logging.info(f"Heartbeat - still alive at {datetime.utcnow()} UTC")
    while True:
        logging.info(f"LOOPing Heartbeat - still alive at {datetime.utcnow()} UTC")
        time.sleep(60)  # 60 seconds
