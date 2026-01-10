import flet as ft

from themes import get_current_theme


class Sidebar(ft.Container):
    def __init__(self, on_navigate):
        theme = get_current_theme()

        super().__init__(
            width=72,
            padding=10,
            bgcolor=theme["surface"],
        )

        def nav_button(icon, route):
            return ft.IconButton(
                icon=icon,
                icon_size=22,
                icon_color=theme["icon_primary"],
                on_click=lambda e: on_navigate(route),
                style=ft.ButtonStyle(
                    overlay_color=theme["surface_hover"],
                ),
            )

        self.content = ft.Column(
            [
                nav_button(ft.Icons.DASHBOARD, "dashboard"),
                nav_button(ft.Icons.PEOPLE, "players"),
                nav_button(ft.Icons.INSIGHTS, "logs"),
                nav_button(ft.Icons.SETTINGS, "settings"),
            ],
            spacing=8,
        )
