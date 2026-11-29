import re
import sys
from extract_text import extract_text

PATTERNS = [
    ("EMAIL",   r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("URL",     r"https?://\S+|www\.\S+"),
    ("PAN",     r"\b[A-Z]{5}\d{4}[A-Z]\b"),
    ("PHONE",   r"(?<!\d)(?:\+91[\s-]?|0)?[6-9]\d{9}(?!\d)"),
    ("AADHAAR", r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"),
]

def mask_pii(text):
    mapping = {}   # original value -> placeholder
    counters = {}

    def make_replacer(label):
        def replace(match):
            value = match.group(0)
            if value not in mapping:
                counters[label] = counters.get(label, 0) + 1
                mapping[value] = f"[{label}_{counters[label]}]"
            return mapping[value]
        return replace

    for label, pattern in PATTERNS:
        text = re.sub(pattern, make_replacer(label), text)

    return text, mapping

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    original = extract_text("samples/Pandiselvi_K_Resume.pdf")
    masked, mapping = mask_pii(original)

    print(masked[:600])
    print("\n--- Masked items ---")
    for value, placeholder in mapping.items():
        print(placeholder)

    with open("samples/masked.txt", "w", encoding="utf-8") as f:
        f.write(masked)