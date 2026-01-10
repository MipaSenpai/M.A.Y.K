import flet as ft

from themes import get_current_theme


class SettingsScreen(ft.Container):
    def __init__(self):
        super().__init__(expand=True, padding=24)
        self.theme = get_current_theme() or {}

        header = ft.Column(
            [
                ft.Text(
                    "Settings",
                    size=28,
                    weight=ft.FontWeight.W_600,
                    color=self.theme.get("text_primary"),
                ),
                ft.Text(
                    "Customize your server experience",
                    size=14,
                    color=self.theme.get("text_secondary"),
                ),
            ],
            spacing=4,
        )

        # Settings categories
        sections = [
            self._create_section(
                title="Server Connection",
                icon=ft.Icons.LINK,
                controls=[
                    ft.Text(
                        "Configure connection to your Minecraft server",
                        size=12,
                        color=self.theme.get("text_secondary"),
                        italic=True,
                    ),
                    self._setting_row(
                        "WebSocket URL", "wss://localhost:8000/ws", editable=True
                    ),
                    ft.ElevatedButton(
                        "Test Connection",
                        style=ft.ButtonStyle(
                            bgcolor=self.theme.get("accent_pin", "#FFE8EC"),
                            overlay_color="#FFDDE2",
                            color="#6D4C41",
                            shape=ft.RoundedRectangleBorder(radius=12),
                        ),
                        on_click=self._test_connection,
                        height=40,
                    ),
                ],
            ),
            self._create_section(
                title="Performance",
                icon=ft.Icons.SPEED,
                controls=[
                    self._slider_row("Save interval (seconds)", 60, 10, 300),
                    self._switch_row("Auto-optimize RAM", True),
                    self._switch_row("Limit TPS to 20", True),
                ],
            ),
            self._create_section(
                title="Moderation",
                icon=ft.Icons.GAVEL,
                controls=[
                    self._switch_row("Auto-kick on high ping", False),
                    self._switch_row("Chat profanity filter", True),
                    self._switch_row("Anti-griefing protection", True),
                ],
            ),
            self._create_section(
                title="Integrations",
                icon=ft.Icons.PLUMBING,
                controls=[
                    self._setting_row(
                        "Discord webhook", "https://discord.com/...", editable=True
                    ),
                    self._switch_row("Enable backups", True),
                    self._setting_row(
                        "Backup frequency", "Every 30 min", editable=False
                    ),
                ],
            ),
            self._create_section(
                title="Security",
                icon=ft.Icons.LOCK,
                controls=[
                    self._switch_row("Whitelist only", False),
                    self._switch_row("Log admin actions", True),
                    self._action_row("Set up 2FA", self._on_2fa_click),
                ],
            ),
            self._create_section(
                title="UI & Notifications",
                icon=ft.Icons.PALETTE,
                controls=[
                    self._dropdown_row(
                        "Language", ["English", "Русский", "Español"], "English"
                    ),
                    self._switch_row("Desktop notifications", True),
                    self._switch_row("Sound alerts", False),
                ],
            ),
        ]

        self.content = ft.Column(
            [header, ft.Container(height=16)] + sections,
            expand=True,
            spacing=20,
            scroll=ft.ScrollMode.ADAPTIVE,
        )

    def _create_section(self, title: str, icon, controls: list) -> ft.Container:
        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Icon(
                                    icon, size=18, color=self.theme.get("text_primary")
                                ),
                                width=36,
                                height=36,
                                border_radius=18,
                                bgcolor=self.theme.get("surface_active", "#E6E9EE"),
                                alignment=ft.Alignment.CENTER,
                            ),
                            ft.Text(
                                title,
                                size=18,
                                weight=ft.FontWeight.W_600,
                                color=self.theme.get("text_primary"),
                            ),
                        ],
                        spacing=12,
                    ),
                    ft.Container(
                        content=ft.Column(controls, spacing=12),
                        padding=ft.padding.only(left=48, top=12),
                    ),
                ],
                spacing=8,
            ),
            padding=20,
            border_radius=16,
            bgcolor=self.theme.get("surface", "#FFFFFF"),
            animate=ft.Animation(200, "easeOut"),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=6,
                color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                offset=ft.Offset(0, 2),
            ),
        )

    def _setting_row(self, label: str, value: str, editable: bool = False) -> ft.Row:
        if editable:
            field = ft.TextField(
                value=value,
                text_size=13,
                content_padding=8,
                border_radius=8,
                color=self.theme.get("searcher_type_text"),
                border_color=self.theme.get("searcher_border"),
                focused_border_color=self.theme.get("accent_pink"),
                hint_style=ft.TextStyle(color=self.theme.get("searcher_hint")),
                height=36,
                expand=True,
            )
        else:
            field = ft.Text(
                value, size=13, color=self.theme.get("text_primary"), expand=True
            )

        return ft.Row(
            [
                ft.Text(
                    label,
                    size=13,
                    weight=ft.FontWeight.W_500,
                    width=160,
                    color=self.theme.get("text_primary"),
                ),
                field,
            ],
            spacing=12,
            alignment=ft.MainAxisAlignment.START,
        )

    def _dropdown_row(self, label: str, options: list, initial: str) -> ft.Row:
        dropdown = ft.Dropdown(
            value=initial,
            options=[ft.dropdown.Option(opt) for opt in options],
            border_radius=8,
            height=36,
            content_padding=8,
            width=200,
            text_style=ft.TextStyle(
                size=13, color=self.theme.get("text_primary", "#6D4C41")
            ),
            bgcolor=self.theme.get("search_bg", "#FCF8F9"),
            border_color=self.theme.get("search_border", "#E8DADA"),
            fill_color=self.theme.get("search_bg"),
        )
        return ft.Row(
            [
                ft.Text(
                    label,
                    size=13,
                    weight=ft.FontWeight.W_500,
                    width=160,
                    color=self.theme.get("text_primary", "#6D4C41"),
                ),
                dropdown,
            ],
            spacing=12,
        )

    def _slider_row(self, label: str, value: int, min_val: int, max_val: int) -> ft.Row:
        slider = ft.Slider(
            value=value,
            min=min_val,
            max=max_val,
            divisions=max_val - min_val,
            label="{value}",
            inactive_color=self.theme.get("slider_track", "#E8DADA"),
            active_color=self.theme.get("slider_active", "#FFE8EC"),
            thumb_color=self.theme.get("slider_thumb", "#FFDDE2"),
            height=24,
        )
        value_text = ft.Text(
            str(value), size=13, color=self.theme.get("text_primary"), width=40
        )

        def on_change(e):
            value_text.value = str(int(e.control.value))
            if self.page:
                self.page.update()

        slider.on_change = on_change

        return ft.Row(
            [
                ft.Text(
                    label,
                    size=13,
                    weight=ft.FontWeight.W_500,
                    width=160,
                    color=self.theme.get("text_primary"),
                ),
                ft.Row(
                    [slider, value_text],
                    expand=True,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
            ],
            spacing=12,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def _switch_row(self, label: str, initial: bool) -> ft.Row:
        switch = ft.Switch(
            value=initial, active_color=self.theme.get("accent_pink", "#EC4899")
        )
        return ft.Row(
            [
                ft.Text(
                    label,
                    size=13,
                    weight=ft.FontWeight.W_500,
                    expand=True,
                    color=self.theme.get("text_primary"),
                ),
                switch,
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )

    def _action_row(self, label: str, on_click) -> ft.Row:
        button = ft.TextButton(
            label,
            on_click=on_click,
            style=ft.ButtonStyle(color=self.theme.get("accent_pink", "#EC4899")),
        )
        return ft.Row([button], alignment=ft.MainAxisAlignment.END)


    def _on_2fa_click(self, e):
        self._show_snack("2FA setup is not implemented yet", "info")

    def _test_connection(self, e):
        self._show_snack("Testing connection... (mock)", "success")

    def _show_snack(self, message: str, level: str = "info"):
        if not self.page:
            return
        color_map = {
            "success": self.theme.get("accent_green", "#4CAF50"),
            "error": self.theme.get("accent_red", "#F44336"),
            "info": self.theme.get("accent_pink", "#EC4899"),
        }
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message, color="white"),
            bgcolor=color_map.get(level, "#6D4C41"),
            duration=2000,
        )
        self.page.snack_bar.open = True
        self.page.update()
