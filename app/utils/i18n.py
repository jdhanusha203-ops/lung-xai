import json
from functools import lru_cache
from pathlib import Path

LANGUAGES = {"en": "English", "ta": "தமிழ்", "hi": "हिन्दी"}
_FILE = Path(__file__).resolve().parent.parent / "translations.json"


@lru_cache(maxsize=1)
def _load():
    with open(_FILE, encoding="utf-8") as f:
        return json.load(f)


def get_lang():
    try:
        import streamlit as st
        return st.session_state.get("lang", "en")
    except Exception:
        return "en"


def t(key, lang=None, **kwargs):
    """Return the text for `key` in the chosen language.
    Falls back to English, then to the key itself."""
    data = _load()
    lang = lang or get_lang()
    text = data.get(lang, {}).get(key) or data["en"].get(key) or key
    return text.format(**kwargs) if kwargs else text
