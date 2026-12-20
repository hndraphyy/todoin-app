import flet as ft

# --- WARNA BRAND (Tetap) ---
COLOR_PRIMARY = "#2D8C64"
COLOR_BG_TOP = "#2D8C64"
COLOR_BG_BOTTOM = "#10452E"
COLOR_BORDER = "#E0E0E0"
COLOR_TEXT_GRAY = "#808080"
COLOR_RED = "#FC5E5E"
COLOR_WHITE = "#FFFFFF"
COLOR_BG_PRIMARY = "#F8F9FD"

# --- UKURAN & STYLE ---
HEIGHT_INPUT = 50
INPUT_BORDER = ft.OutlineInputBorder(
    border_radius=8, 
    side=ft.BorderSide(width=1, color="#E0E0E0") # Akan kita timpa secara dinamis nanti
)

# --- PALET WARNA UI (Light & Dark) ---
LIGHT_THEME = {
    "bg_primary": "#F8F9FD",   # Background halaman
    "card_bg": "#FFFFFF",      # Background Card
    "text_main": "#000000",    # Teks utama
    "text_gray": "#808080",    # Teks sekunder
    "border": "#E0E0E0",       # Garis tepi
    "sidebar_active_bg": "#FFFFFF",
}

DARK_THEME = {
    "bg_primary": "#121212",   # Background halaman (abu-abu sangat gelap)
    "card_bg": "#1E1E1E",      # Background Card (abu-abu gelap)
    "text_main": "#FFFFFF",    # Teks utama
    "text_gray": "#B0B0B0",    # Teks sekunder
    "border": "#333333",       # Garis tepi lebih gelap
    "sidebar_active_bg": "#2C2C2C", # Warna menu sidebar saat aktif
}

# Fungsi pembantu untuk mengambil warna sesuai mode
def get_ui_color(page: ft.Page, key: str) -> str:
    if page.theme_mode == ft.ThemeMode.DARK:
        return DARK_THEME.get(key, "#FFFFFF")
    return LIGHT_THEME.get(key, "#000000")