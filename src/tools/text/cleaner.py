import re
from ..logger.logger import get_logger

logger = get_logger(__name__)

def clean_txt(text: str) -> str:
    try:
        text = re.sub(r'[^\w\s]', '', text)
        lines = [line for line in text.split("\n") if line.strip()]
        return "\n".join(lines)
    except Exception as e:
        logger.error(f"clean_text error: {e}")
        raise
