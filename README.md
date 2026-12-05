# uz-data-norm

Zero-dependency Python utilities for normalizing Central Asian telecom phone prefixes, validating regional formats, and lossless Cyrillic-to-Latin transliteration.

## Installation

```bash
pip install uz-data-norm
```

## Quick Usage

```python
from normalizer import normalize_uz_phone, to_latin

print(normalize_uz_phone("99 222-12-34"))  # +998992221234
print(to_latin("Тошкент шаҳри"))          # Toshkent shahri
```

## License

MIT
