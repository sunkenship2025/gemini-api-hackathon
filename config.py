import os
from typing import Dict, Iterable

from dotenv import load_dotenv

load_dotenv()

REQUIRED_API_KEYS: Iterable[str] = ("GEMINI_API_KEY", "SERPAPI_KEY")
_PLACEHOLDER_PREFIXES = ("YOUR_", "REPLACE", "INSERT", "CHANGE")


def _looks_like_placeholder(value: str) -> bool:
    trimmed = value.strip()
    if not trimmed:
        return True
    upper = trimmed.upper()
    return any(upper.startswith(prefix) for prefix in _PLACEHOLDER_PREFIXES)


def verify_api_keys() -> Dict[str, str]:
    """Ensure required API keys are present and non-placeholder.

    Returns a mapping of key names to their configured value on success.
    Raises RuntimeError with a detailed message if validation fails.
    """
    values = {name: os.getenv(name, "") for name in REQUIRED_API_KEYS}

    missing = [name for name, value in values.items() if not value]
    placeholder = [name for name, value in values.items() if value and _looks_like_placeholder(value)]

    if missing or placeholder:
        issues = []
        if missing:
            issues.append(f"Missing: {', '.join(missing)}")
        if placeholder:
            issues.append(
                "Placeholders detected (update these with real secrets): "
                + ", ".join(placeholder)
            )
        raise RuntimeError("Environment validation failed.\n" + "\n".join(f"- {issue}" for issue in issues))

    return values
