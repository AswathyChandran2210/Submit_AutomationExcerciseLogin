import time
from datetime import datetime

def generate_dynamic_email(base_name="automation", domain="gmail.com"):
    """
    Generates a unique dynamic email address using the current timestamp.
    Example output: davidwilliam_YYYYMMDDHHMMSS@gmail.com
    """
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"{base_name}_{timestamp}@{domain}"
