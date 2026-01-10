import flet as ft

from themes import get_current_theme


def _avatar(nickname: str, theme: dict):
    return ft.Container(
        width=40,
        height=40,
        border_radius=20,
        bgcolor=theme.get("surface_active", "#E6E9EE"),
        alignment=ft.Alignment.CENTER,
        content=ft.Text(
            nickname[0].upper() if nickname else "?",
            color=theme.get("text_primary", "#1F2937"),
            size=16,
            weight=ft.FontWeight.BOLD,
        ),
    )


class PlayerCard(ft.Container):
    def __init__(self, nickname, ping, online_time, dimension, on_kick, on_ban):
        theme = get_current_theme() or {}
        self.theme = theme
        self.default_bg = theme.get("surface", "#FFFFFF")
        self.nickname = nickname
        self.dimension = dimension
        
        dim_icon = {
            "Overworld": ft.Icons.LANDSCAPE,
            "Nether": ft.Icons.VOLCANO,
            "End": ft.Icons.STARS,
        }.get(dimension, ft.Icons.HELP)

        info_row = ft.Row(
            [
                ft.Icon(
                    ft.Icons.ACCESS_TIME, size=14, color=theme.get("icon_secondary")
                ),
                ft.Text(online_time, size=12, color=theme.get("text_secondary")),
                ft.Container(width=12),
                ft.Icon(
                    ft.Icons.SIGNAL_CELLULAR_ALT,
                    size=14,
                    color=theme.get("icon_secondary"),
                ),
                ft.Text(f"{ping}ms", size=12, color=theme.get("text_secondary")),
            ],
            spacing=6,
        )

        # Buttons Kick/Ban
        kick_btn = ft.IconButton(
            icon=ft.Icons.LOGOUT,
            icon_color=theme.get("accent_green"),
            tooltip="Kick",
            on_click=lambda e: on_kick(nickname),
        )

        ban_btn = ft.IconButton(
            icon=ft.Icons.BLOCK,
            icon_color=theme.get("accent_red"),
            tooltip="Ban",
            on_click=lambda e: on_ban(nickname),
        )

        super().__init__(
            padding=ft.padding.symmetric(vertical=12, horizontal=16),
            border_radius=16,
            bgcolor=self.default_bg,
            animate_scale=ft.Animation(150, "easeOut"),
            content=ft.Row(
                [
                    _avatar(nickname, theme),
                    ft.Column(
                        [
                            ft.Text(
                                nickname,
                                size=16,
                                weight=ft.FontWeight.W_600,
                                color=theme.get("text_primary"),
                            ),
                            info_row,
                        ],
                        expand=True,
                        spacing=4,
                    ),
                    ft.Row([kick_btn, ban_btn], spacing=6),
                    ft.Icon(dim_icon, color=theme.get("icon_secondary"), size=20),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
        )

        self.on_hover = self._hover

    def _hover(self, e: ft.HoverEvent):
        if e.data == "true":
            self.scale = 1.02
            self.bgcolor = self.theme.get("surface_hover", "#F0F2F5")
        else:
            self.scale = 1.0
            self.bgcolor = self.default_bg
        self.update()
