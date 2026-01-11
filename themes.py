from typing import Callable, List

# === Light theme ===
LIGHT_THEME = {
    # Base
    "background": "#FFF5F7",
    "surface": "#F8EDEE",
    "surface_active": "#F2E4E5",
    "surface_hover": "#FFE8EC",
    "surface_dim": "#FFE8EC",
    # Text
    "text_primary": "#5A3935",
    "text_secondary": "#9E7B75",
    "text_title": "#6D4C41",
    "text_muted": "#B8AC9F",
    "dashboard_info_text": "#6B7280",
    "dashboard_logs_text": "#9CA3AF",
    # Accent
    "accent_green": "#66BB6A",
    "accent_yellow": "#FFB74D",
    "accent_red": "#F2C8CB",
    "accent_blue": "#64B5F6",
    "accent_pink": "#FFDDE2",
    # Top bar
    "top_bar_background": "#FFE8EC",
    "top_bar_server_text": "#4A4A4A",
    # Icons
    "icon_primary": "#8D6E63",
    "icon_secondary": "#A58B85",
    # Searcher
    "searcher_border": "#E8DADA",
    "searcher_type_text": "#6D4C41",
    "searcher_hint": "#9E7B75",
    # Console
    "console_info": "#A58B85",
    "console_warn": "#FFCC80",
    "console_error": "#EF9A9A",
    # Slider
    "slider_active": "#FFDDE2",
    "slider_thumb": "#FFDDE2",
    # Other
    "filter_btn_text": "#6D4C41",
    "filter_btn_bg": "#FFDDE2",
    "sender_hint": "#A0AEC0",
    "search_bg": "#FCF8F9",
}

# === Dark theme ===
DARK_THEME = {
    # Base
    "background": "#1A1819",  # очень тёмный серо-коричневый (не чёрный!)
    "surface": "#232122",  # фон карточек, полей ввода
    "surface_active": "#2B292A",  # при наведении или активном состоянии
    "surface_hover": "#282627",  # hover на кнопках, пунктах
    "surface_dim": "#383637",  # слегка затемнённый фон (например, для оверлеев)
    # Text
    "text_primary": "#E0D6C9",  # тёплый бежевый (как старая бумага)
    "text_secondary": "#B8AC9F",  # чуть темнее — для времени, описаний
    "text_title": "#D1C5B8",
    "text_muted": "#B8AC9F",
    "dashboard_info_text": "#9CA3AF",
    "dashboard_logs_text": "#9CA3AF",
    # Accent
    "accent_green": "#81C784",  # мягкий зелёный (немного ярче, чем в светлой)
    "accent_yellow": "#FFCC80",  # тёплый персиково-жёлтый
    "accent_red": "#EF9A9A",  # мягкий розово-красный (не кричащий)
    "accent_blue": "#81ACC4",  # серо-голубой (нейтральный, как небо)
    "accent_pink": "#FF8FA3",  # приглушённый розовый (только для статусов)
    # Top bar
    "top_bar_background": "#252324",  # чуть светлее фона — выделяется
    "top_bar_server_text": "#D1C5B8",  # как text_title
    # Icons
    "icon_primary": "#C9BDB2",  # тёплый серо-бежевый
    "icon_secondary": "#A89C93",  # чуть темнее
    # Searcher
    "searcher_border": "#3A3738",  # тонкая рамка — чуть светлее surface
    "searcher_type_text": "#E0D6C9",  # как основной текст
    "searcher_hint": "#A89C93",  # как icon_secondary
    # Console
    "console_info": "#A89C93",
    "console_warn": "#FFCC80",
    "console_error": "#EF9A9A",
    # Slider
    "slider_active": "#B8AC9F",  # акцентный цвет (можно заменить на accent_blue)
    "slider_thumb": "#E0D6C9",  # персик — приятный контраст
    # Other
    "filter_btn_text": "#D1C5B8",
    "filter_btn_bg": "#2B292A",
    "sender_hint": "#A89C93",
    "search_bg": "#232122",  # как surface
}

_CURRENT_THEME = DARK_THEME
_listeners: List[Callable] = []

def get_current_theme():
    return _CURRENT_THEME

def toggle_theme():
    global _CURRENT_THEME
    _CURRENT_THEME = DARK_THEME if _CURRENT_THEME == LIGHT_THEME else LIGHT_THEME
    for listener in _listeners:
        listener(_CURRENT_THEME)

def add_theme_listener(callback: Callable):
    _listeners.append(callback)

def remove_theme_listener(callback: Callable):
    if callback in _listeners:
        _listeners.remove(callback)