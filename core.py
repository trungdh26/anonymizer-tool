
import re
import random
import string
from utils import *


def detect_sensitive_data(text):
    detected = []

    patterns = [
        # email
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        # sdt + CCCD
         r'(?<!\d)\d{6,}(?!\d)',
        # ngày sinh
        r'\d{1,2}/\d{1,2}/\d{4}',
        # số tài khoản
        r'\b[1-9][0-9]{9,14}\b',
    ]
    for pattern in patterns:
        matches = re.findall(pattern, text)
        detected.extend(matches)
    detected = [d for d in detected if d != '0']

    return list(set(detected))

def generate_mask():
    chars = string.ascii_letters + string.digits
    return "#" + ''.join(random.choices(chars, k=6))


def mask_data(text):
    mapping = {}
    values = detect_sensitive_data(text)
    for value in values:
        if value and value not in mapping:
            mapping[value] = generate_mask()

    masked = text
    for value, mask in mapping.items():
        masked = masked.replace(value, mask)
    return masked, mapping


def unmask_data(masked_text, mapping):
    result = masked_text
    for value, mask in mapping.items():
        result = result.replace(mask, value)
    return result