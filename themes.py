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
    "slider_active": "#FFE8EC",
    "slider_thumb": "#FFDDE2",
    "slider_thumb_hover": "#FFB74D",
    
    #Other
    "filter_btn_text": "#6D4C41",
    "sender_hint": "#A0AEC0",
    "search_bg": "#FCF8F9",
    
}

_CURRENT_THEME = LIGHT_THEME


def get_current_theme():
    return _CURRENT_THEME
