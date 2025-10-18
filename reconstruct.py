import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

_MODEL_CACHE = None
_PLACEHOLDER_TOKENS = {"YOUR_MODEL_NAME", "MODEL_NAME"}
_MODEL_PREFERENCES = [
    "models/gemini-2.0-flash",
    "models/gemini-2.5-flash",
    "models/gemini-2.5-flash-lite",
    "models/gemini-1.5-flash-latest",
    "models/gemini-1.5-flash",
]


def _normalize_model_name(raw: str) -> str:
    normalized = raw.strip()
    if not normalized:
        raise ValueError("GEMINI_MODEL cannot be blank.")
    upper = normalized.upper()
    if upper in _PLACEHOLDER_TOKENS:
        raise ValueError(
            "Invalid GEMINI_MODEL provided. Set it to a valid Gemini model, e.g."
            " 'models/gemini-2.5-flash' or 'gemini-2.5-flash-lite'."
        )
    if not normalized.startswith("models/"):
        normalized = f"models/{normalized}"
    return normalized


def _fetch_available_models(api_key: str):
    global _MODEL_CACHE
    if _MODEL_CACHE is not None:
        return _MODEL_CACHE

    url = "https://generativelanguage.googleapis.com/v1beta/models"
    models = []
    page_token = None

    while True:
        request_params = {"key": api_key}
        if page_token:
            request_params["pageToken"] = page_token
        response = requests.get(url, params=request_params, timeout=10)
        if response.status_code != 200:
            print(
                f"Warning: unable to auto-detect Gemini model (status {response.status_code}). "
                f"Response: {response.text}"
            )
            break
        payload = response.json()
        models.extend(model.get("name") for model in payload.get("models", []) if model.get("name"))
        page_token = payload.get("nextPageToken")
        if not page_token:
            break

    _MODEL_CACHE = models
    return _MODEL_CACHE


def _resolve_model_name(api_key: str) -> str:
    env_model = os.getenv("GEMINI_MODEL", "").strip()
    if env_model:
        return _normalize_model_name(env_model)

    available = _fetch_available_models(api_key)
    if available:
        for candidate in _MODEL_PREFERENCES:
            if candidate in available:
                return candidate
        raise RuntimeError(
            "No preferred Gemini models were found in your project. Set GEMINI_MODEL explicitly.\n"
            "Available models: " + ", ".join(sorted(available))
        )

    # If we cannot list models (common on API key auth), fall back to the first preferred model.
    fallback = _MODEL_PREFERENCES[0]
    print(
        "Warning: unable to fetch Gemini model catalog; defaulting to",
        fallback,
        "(set GEMINI_MODEL to override).",
    )
    return fallback


def _build_gemini_url(api_key: str) -> str:
    model_name = _resolve_model_name(api_key)
    return f"https://generativelanguage.googleapis.com/v1beta/{model_name}:generateContent"


def reconstruct(fragment):
    """Send the fragment to Gemini API and return reconstructed text."""

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Please set it in a .env file or environment variables.")

    gemini_url = _build_gemini_url(api_key)

    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{
            "parts": [{
                "text": (
                    "You are a historian of early internet culture. "
                    "Reconstruct and explain this message clearly:\n\n"
                    f"{fragment}\n\n"
                    "Return only the reconstructed version of the text."
                )
            }]
        }]
    }

    params = {"key": api_key}
    r = requests.post(gemini_url, headers=headers, params=params, json=payload)

    if r.status_code != 200:
        print("Error:", r.status_code, r.text)
    r.raise_for_status()

    data = r.json()
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()
