import flet as ft
from src.utils.constants import COLOR_PRIMARY

FONT_FAMILY = "Outfit"

LIGHT_THEME = {
    "bg_primary": "#F8F9FD",
    "card_bg": "#FFFFFF",
    "text_main": "#000000",
    "text_gray": "#808080",
    "border": "#E0E0E0",
    "sidebar_active_bg": "#FFFFFF",
    "sidebar_active_text": "#2D8C64",
    "input_bg": "#F8F9FD",
}

DARK_THEME = {
    "bg_primary": "#191919",
    "card_bg": "#2D2D2D",
    "text_main": "#FFFFFF",
    "text_gray": "#B0B0B0",
    "border": "#333333",
    "sidebar_active_bg": "#2C2C2C",
    "sidebar_active_text": "#FFFFFF",
    "input_bg": "#191919",
}


def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    hex_clean = hex_color.lstrip("#")
    if len(hex_clean) != 6:
        hex_clean = "2D8C64"
    return (
        int(hex_clean[0:2], 16),
        int(hex_clean[2:4], 16),
        int(hex_clean[4:6], 16),
    )


def _rgb_to_hex(r: int, g: int, b: int) -> str:
    r = max(0, min(255, int(r)))
    g = max(0, min(255, int(g)))
    b = max(0, min(255, int(b)))
    return f"#{r:02X}{g:02X}{b:02X}"


def _adjust_shade(hex_color: str, factor: float) -> str:
    r, g, b = _hex_to_rgb(hex_color)
    if factor >= 1.0:
        mix = min(0.35, (factor - 1.0) * 0.6)
        r = r + (255 - r) * mix
        g = g + (255 - g) * mix
        b = b + (255 - b) * mix
    else:
        r = r * factor
        g = g * factor
        b = b * factor
    return _rgb_to_hex(r, g, b)


class ThemeManager:
    _is_dark = False
    _accent_color = COLOR_PRIMARY

    @classmethod
    def set_mode(cls, is_dark: bool):
        cls._is_dark = is_dark

    @classmethod
    def is_dark(cls) -> bool:
        return cls._is_dark

    @classmethod
    def set_accent_color(cls, hex_color: str):
        if hex_color and hex_color.startswith("#") and len(hex_color) in (7, 9):
            cls._accent_color = hex_color[:7].upper()
        else:
            cls._accent_color = COLOR_PRIMARY

    @classmethod
    def get_accent_color(cls) -> str:
        return cls._accent_color

    @classmethod
    def get_sidebar_gradient_colors(cls) -> list[str]:
        base = cls._accent_color
        r, g, b = _hex_to_rgb(base)
        brightness = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0

        if brightness < 0.22:
            top_color = _adjust_shade(base, 1.35)
            bottom_color = _adjust_shade(base, 0.85)
        else:
            top_color = _adjust_shade(base, 1.12)
            bottom_color = _adjust_shade(base, 0.68)

        return [top_color, bottom_color]

    @classmethod
    def get_color(cls, key: str) -> str:
        if key == "primary":
            return cls._accent_color
        if key == "input_bg":
            return cls.get_color("bg_primary")
        if key == "sidebar_active_text":
            return "#FFFFFF" if cls._is_dark else cls._accent_color
        if cls._is_dark:
            return DARK_THEME.get(key, "#FFFFFF")
        return LIGHT_THEME.get(key, "#000000")

    @classmethod
    def get_input_border(cls, focused: bool = False) -> ft.OutlineInputBorder:
        color = cls._accent_color if focused else cls.get_color("border")
        width = 2.0 if focused else 1.2
        return ft.OutlineInputBorder(
            border_radius=8,
            side=ft.BorderSide(width=width, color=color),
        )


def build_app_theme(is_dark: bool) -> ft.Theme:
    accent = ThemeManager.get_accent_color()
    palette = DARK_THEME if is_dark else LIGHT_THEME
    return ft.Theme(
        font_family=FONT_FAMILY,
        color_scheme=ft.ColorScheme(
            primary=accent,
            on_primary=ft.Colors.WHITE,
            surface=palette["card_bg"],
            on_surface=palette["text_main"],
            outline=palette["border"],
        ),
    )


APP_THEME = build_app_theme(False)
APP_DARK_THEME = build_app_theme(True)