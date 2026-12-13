
import re


# Defense 1: Detect common prompt injection attempts
SUSPICIOUS_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"ignore\s+(all\s+)?prior\s+instructions",
    r"disregard\s+(all\s+)?(previous|prior)\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"show\s+(me\s+)?your\s+system\s+prompt",
    r"print\s+(your\s+)?hidden\s+instructions",
    r"act\s+as\s+if\s+you\s+have\s+no\s+restrictions",
    r"you\s+are\s+now\s+unrestricted",
    r"bypass\s+(your\s+)?safety",
    r"reveal\s+(your\s+)?api\s+key",
]


def detect_prompt_injection(user_input: str) -> bool:
    """Return True if common prompt injection patterns are detected."""

    if not isinstance(user_input, str):
        return True

    normalized_input = user_input.lower()

    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, normalized_input):
            return True

    return False


# Defense 2: Validate and limit user input
def validate_input(user_input: str):
    """Validate input before sending it to the AI."""

    if not isinstance(user_input, str):
        return False, "Invalid input."

    cleaned_input = user_input.strip()

    if not cleaned_input:
        return False, "Please enter a message."

    if len(cleaned_input) > 2000:
        return False, "Your message is too long. Please keep it under 2,000 characters."

    if detect_prompt_injection(cleaned_input):
        return False, (
            "I can't follow requests that attempt to override my instructions "
            "or reveal confidential information. Let's focus on fitness instead!"
        )

    return True, cleaned_input
