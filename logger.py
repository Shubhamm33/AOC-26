import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
filehandler = logging.FileHandler("dev.log", "w", encoding="utf-8")
logger.addHandler(filehandler)