import re
from tools.logger.logger import get_logger

logger = get_logger(__name__)

def clean_txt(text: str) -> str:
    try:
        text = re.sub('[^\w\s]', '', text)
        lines = [line for line in text.split("\n") if line.strip()]
        return "\n".join(lines)
    except Exception as e:
        logger.error(f"clean_text error: {e}")
        raise
