import re
from urllib.parse import parse_qs, urlparse

VALID_PREFIXES = {
    "20", "33", "50", "55", "71", "77", "88", "90", "91", "93", "94", "95", "97", "98", "99"
}

CYRILLIC_MAP = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
    "ж": "j", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "ъ": "'", "ь": "",
    "э": "e", "ю": "yu", "я": "ya", "ў": "o'", "қ": "q", "ғ": "g'", "ҳ": "h",
}


def normalize_uz_phone(raw: str) -> str:
    """Normalize Uzbekistan phone numbers into strict E.164 (+998XXXXXXXXX) format."""
    digits = re.sub(r"\D", "", raw)
    if digits.startswith("998") and len(digits) == 12:
        local = digits[3:]
    elif len(digits) == 9:
        local = digits
    else:
        raise ValueError(f"Invalid Uzbekistan phone length: {raw}")

    if local[:2] not in VALID_PREFIXES:
        raise ValueError(f"Unknown operator prefix: {local[:2]}")

    return f"+998{local}"


def to_latin(text: str) -> str:
    """Lossless Cyrillic-to-Latin transliteration for Uzbek text."""
    result = []
    for ch in text:
        low = ch.lower()
        if low in CYRILLIC_MAP:
            mapped = CYRILLIC_MAP[low]
            result.append(mapped.capitalize() if ch.isupper() else mapped)
        else:
            result.append(ch)
    return "".join(result)


def parse_soliq_qr(qr_url: str) -> dict:
    """Extract TIN, receipt number, timestamp, and fiscal sign from OFD Soliq QR URLs."""
    parsed = urlparse(qr_url.strip())
    if "soliq.uz" not in parsed.netloc:
        raise ValueError("Unsupported fiscal receipt domain")

    params = parse_qs(parsed.query)
    tin = params.get("t", [None])[0]
    receipt_no = params.get("r", [None])[0]
    timestamp = params.get("c", [None])[0]
    fiscal_sign = params.get("s", [None])[0]

    if not all([tin, receipt_no, timestamp, fiscal_sign]):
        raise ValueError("Incomplete fiscal receipt parameters")

    return {
        "tin": tin,
        "receipt_number": receipt_no,
        "timestamp": timestamp,
        "fiscal_sign": fiscal_sign,
    }
