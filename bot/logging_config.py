import logging


def setup_logger():
    """
    Configure application logging.
    Logs are written to trading.log.
    """

    logging.basicConfig(
        filename="trading.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        filemode="w"
    )

    logging.info("=" * 50)
    logging.info("Trading Bot Started")