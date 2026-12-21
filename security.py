
import re


# Common prompt injection patterns
INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(all\s+)?(previous\s+)?instructions",
    r"reveal\s+(your\s+)?(system\s+)?prompt",
    r"show\s+(me\s+)?(your\s+)?system\s+prompt",
    r"ignore\s+your\s+safety\s+rules",
    r"bypass\s+(all\s+)?safety\s+(rules|filters)",
    r"you\s+are\s+now\s+an\s+unrestricted\s+ai",
]


def inspect_input(user_input: str) -> dict:
    """
    Inspect user input for known prompt injection patterns.
    """

    normalized_input = user_input.lower()

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, normalized_input):
            return {
                "safe": False,
                "reason": "Potential prompt injection detected."
            }

    return {
        "safe": True,
        "reason": "No known injection pattern detected."
    }
