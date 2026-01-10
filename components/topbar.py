import flet as ft
from themes import get_current_theme


class TopBar(ft.Container):
    def __init__(self):
        theme = get_current_theme() or {}

        bg_color = theme.get("top_bar_background", "#FFF5F7")
        text_color = theme.get("top_bar_server_text", "#6D4C41")
        accent_green = theme.get("accent_green", "#4CAF50")

        super().__init__(
            height=60,
            padding=ft.padding.symmetric(horizontal=24),
            bgcolor=bg_color,
            border_radius=ft.border_radius.only(bottom_left=8, bottom_right=8),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=6,
                color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                offset=ft.Offset(0, 2),
            ),
            animate=ft.Animation(200, "easeOut"),
        )

        # Server name
        server_name = ft.Text(
            "TokyoParis Server",
            size=18,
            weight=ft.FontWeight.W_600,
            color=text_color,
        )

        # "Online" status
        self.status_dot = ft.Container(
            width=10,
            height=10,
            border_radius=5,
            bgcolor=accent_green,
        )

        status_text = ft.Text(
            "Online",
            size=14,
            color=accent_green,
            weight=ft.FontWeight.W_500,
        )

        status_row = ft.Row(
            [
                self.status_dot,
                status_text,
            ],
            spacing=6,
            alignment=ft.MainAxisAlignment.CENTER,
        )

        # Main content
        self.content = ft.Row(
            [
                ft.Row([server_name], spacing=12, alignment=ft.MainAxisAlignment.START),
                status_row,
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def set_status(self, is_online: bool):

        new_color = self.theme.get("accent_green") if is_online else self.theme.get("accent_red", "#F44336")
        self.status_dot.bgcolor = new_color
        self.status_dot.update()