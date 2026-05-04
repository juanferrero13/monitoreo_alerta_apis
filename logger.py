import logging


def setup_global_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(name)s] [%(levelname)s] %(message)s",
        handlers=[logging.FileHandler("automation.log"), logging.StreamHandler()],
    )
