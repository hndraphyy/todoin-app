import json
import os

PREFS_DIR = os.path.join(os.path.expanduser("~"), ".todoin-app")
PREFS_FILE = os.path.join(PREFS_DIR, "prefs.json")

DEFAULT_ACCENT_COLOR = "#2D8C64"

DEFAULT_PREFS = {
    "lang": "en",
    "dark_mode": False,
    "accent_color": DEFAULT_ACCENT_COLOR,
}


def load_prefs() -> dict:
    try:
        if os.path.exists(PREFS_FILE):
            with open(PREFS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                accent = data.get("accent_color", DEFAULT_ACCENT_COLOR)
                if not isinstance(accent, str) or not accent.startswith("#"):
                    accent = DEFAULT_ACCENT_COLOR
                return {
                    "lang": data.get("lang", DEFAULT_PREFS["lang"]),
                    "dark_mode": bool(data.get("dark_mode", DEFAULT_PREFS["dark_mode"])),
                    "accent_color": accent.upper(),
                }
    except Exception:
        pass
    return DEFAULT_PREFS.copy()


def save_prefs(
    lang: str | None = None,
    dark_mode: bool | None = None,
    accent_color: str | None = None,
) -> dict:
    os.makedirs(PREFS_DIR, exist_ok=True)
    current = load_prefs()
    if lang is not None:
        current["lang"] = lang
    if dark_mode is not None:
        current["dark_mode"] = bool(dark_mode)
    if accent_color is not None:
        current["accent_color"] = accent_color.upper()

    with open(PREFS_FILE, "w", encoding="utf-8") as f:
        json.dump(current, f, indent=2)
    return current