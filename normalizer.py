import re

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
    result = []
    for ch in text:
        low = ch.lower()
        if low in CYRILLIC_MAP:
            mapped = CYRILLIC_MAP[low]
            result.append(mapped.capitalize() if ch.isupper() else mapped)
        else:
            result.append(ch)
    return "".join(result)

