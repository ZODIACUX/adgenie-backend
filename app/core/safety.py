from detoxify import Detoxify
import re

DECEPTIVE_KEYWORDS = [
    r"\bgratis\b", r"\bmilagro\b", r"\b100%\s*efectivo\b",
    r"\bcura\b", r"\bsin\s+esfuerzo\b", r"\bgarantizado\b"
]

def is_input_safe(text: str) -> bool:
    results = Detoxify("original").predict(text)
    if any(v > 0.7 for v in results.values()):
        return False
    for pattern in DECEPTIVE_KEYWORDS:
        if re.search(pattern, text, re.IGNORECASE):
            return False
    if any(brand in text.lower() for brand in ["nike", "apple", "gucci", "adidas"]):
        return False
    return True