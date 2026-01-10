import flet as ft

from themes import get_current_theme


class StatCard(ft.Container):
    def __init__(self, title, value, icon, value_color):
        theme = get_current_theme() or {}

        self.default_bg = theme.get("surface", "#FFFFFF")

        super().__init__(
            width=230,
            height=130,
            padding=16,
            border_radius=18,
            bgcolor=self.default_bg,
            animate_scale=ft.Animation(200, "easeOut"),
        )

        self.content = ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            icon,
                            size=20,
                            color=theme.get("icon_secondary", "#999999"),
                        ),
                        ft.Text(
                            title,
                            size=12,
                            color=theme.get("text_secondary", "#666666"),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Container(expand=True),
                ft.Text(
                    value,
                    size=30,
                    weight=ft.FontWeight.BOLD,
                    color=value_color,
                ),
            ]
        )

        self.theme = theme
        self.on_hover = self._hover

    def _hover(self, e: ft.HoverEvent):
        if e.data == "true":
            self.scale = 1.03
            self.bgcolor = self.theme.get("surface_hover", self.default_bg)
        else:
            self.scale = 1.0
            self.bgcolor = self.default_bg
        self.update()
