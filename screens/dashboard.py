import flet as ft

from components.stat_card import StatCard
from themes import get_current_theme


class Dashboard(ft.Container):
    def __init__(self):
        super().__init__(expand=True, padding=28)

        theme = get_current_theme() or {}

        header = ft.Column(
            [
                ft.Text(
                    "Dashboard",
                    size=28,
                    weight=ft.FontWeight.W_600,
                    color=theme.get("text_primary", "#000000"),
                ),
                ft.Text(
                    "Server overview and live status",
                    size=13,
                    color=theme.get("text_secondary", "#666666"),
                ),
            ],
            spacing=4,
        )

        stats = ft.Row(
            [
                StatCard(
                    "PLAYERS", "12 / 50", ft.Icons.PEOPLE, theme.get("accent_green")
                ),
                StatCard("TPS", "19.98", ft.Icons.SPEED, theme.get("accent_blue")),
                StatCard(
                    "RAM", "4.2 / 8 GB", ft.Icons.MEMORY, theme.get("accent_green")
                ),
                StatCard("UPTIME", "2d 4h", ft.Icons.TIMER, theme.get("accent_blue")),
            ],
            spacing=16,
            wrap=True,
        )

        server_status = ft.Container(
            padding=20,
            border_radius=20,
            bgcolor=theme.get("surface", "#FFFFFF"),
            content=ft.Column(
                [
                    ft.Text(
                        "Server status",
                        size=16,
                        weight=ft.FontWeight.W_600,
                        color=theme.get("text_primary", "#000000"),
                    ),
                    ft.Container(height=8),
                    _status_row("Status", "Online", theme.get("accent_green")),
                    _status_row("Version", "1.21.1", theme.get("text_secondary")),
                    _status_row("World", "Survival", theme.get("text_secondary")),
                    _status_row("Seed", "••••••••", theme.get("text_muted")),
                ],
                spacing=6,
            ),
            expand=True,
        )

        events = ft.Container(
            padding=20,
            border_radius=20,
            bgcolor=theme.get("surface", "#FFFFFF"),
            content=ft.Column(
                [
                    ft.Text(
                        "Recent events",
                        size=16,
                        weight=ft.FontWeight.W_600,
                        color=theme.get("text_primary", "#000000"),
                    ),
                    ft.Container(height=8),
                    _event("Player Bebrowskiy joined"),
                    _event("Player Notch left"),
                    _event("Mipa died in the End"),
                ],
                spacing=8,
            ),
            expand=True,
        )

        lower = ft.Row(
            [server_status, events],
            spacing=16,
            expand=True,
        )

        self.content = ft.Column(
            [
                header,
                ft.Container(height=24),
                stats,
                ft.Container(height=20),
                lower,
            ],
            expand=True,
        )


theme = get_current_theme() or {}


def _status_row(label, value, color):
    return ft.Row(
        [
            ft.Text(label, size=13, color=theme.get("dashboard_info_text")),
            ft.Text(value, size=13, color=color),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )


def _event(text):
    return ft.Row(
        [
            ft.Icon(ft.Icons.CIRCLE, size=8, color=theme.get("dashboard_logs_text")),
            ft.Text(text, size=13, color=theme.get("dashboard_logs_text")),
        ],
        spacing=8,
    )
