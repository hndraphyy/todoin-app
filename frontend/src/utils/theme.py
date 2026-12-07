import flet as ft
from src.utils.constants import COLOR_PRIMARY

FONT_FAMILY = "Outfit"

# --- PALET WARNA UI ---
LIGHT_THEME = {
    "bg_primary": "#F8F9FD",
    "card_bg": "#FFFFFF",
    "text_main": "#000000",
    "text_gray": "#808080",
    "border": "#E0E0E0",
    "sidebar_active_bg": "#FFFFFF",
    "sidebar_active_text": "#2D8C64",
    "input_bg": "#FFFFFF",
}

DARK_THEME = {
    "bg_primary": "#191919",
    "card_bg": "#2D2D2D",
    "text_main": "#FFFFFF",
    "text_gray": "#B0B0B0",
    "border": "#333333",
    "sidebar_active_bg": "#2C2C2C",
    "sidebar_active_text": "#FFFFFF",
    "input_bg": "#1E1E1E",
}

# --- THEME MANAGER ---
class ThemeManager:
    _is_dark = False

    @classmethod
    def set_mode(cls, is_dark: bool):
        cls._is_dark = is_dark

    @classmethod
    def is_dark(cls):
        return cls._is_dark

    @classmethod
    def get_color(cls, key: str) -> str:
        if cls._is_dark:
            return DARK_THEME.get(key, "#FFFFFF")
        return LIGHT_THEME.get(key, "#000000")

# --- TEMA Flet (Native) ---
APP_THEME = ft.Theme(
    font_family=FONT_FAMILY,
    color_scheme=ft.ColorScheme(primary=COLOR_PRIMARY, surface=LIGHT_THEME["card_bg"], on_surface=LIGHT_THEME["text_main"])
)

APP_DARK_THEME = ft.Theme(
    font_family=FONT_FAMILY,
    color_scheme=ft.ColorScheme(primary=COLOR_PRIMARY, surface=DARK_THEME["card_bg"], on_surface=DARK_THEME["text_main"])
)