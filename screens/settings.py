import flet as ft

from themes import get_current_theme, LIGHT_THEME, DARK_THEME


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
                            bgcolor=self.theme.get("filter_btn_bg", "#FFE8EC"),
                            overlay_color=self.theme.get("surface_dim"),
                            color=self.theme.get("filter_btn_text"),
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
                title="Appearance",
                icon=ft.Icons.BRUSH,
                controls=[
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Row(
                                    [
                                        ft.Icon(ft.Icons.WB_SUNNY_OUTLINED, size=16),
                                        ft.Text("Light", size=13),
                                    ],
                                    spacing=6,
                                ),
                                padding=ft.padding.symmetric(horizontal=16, vertical=8),
                                border_radius=12,
                                bgcolor=self.theme.get("filter_btn_bg") if get_current_theme() != LIGHT_THEME else self.theme.get("surface_active"),
                                on_click=lambda _: self._set_theme("light"),
                                animate=ft.Animation(200, "easeOut"),
                            ),
                            ft.Container(
                                content=ft.Row(
                                    [
                                        ft.Icon(ft.Icons.NIGHTLIGHT_OUTLINED, size=16),
                                        ft.Text("Dark", size=13),
                                    ],
                                    spacing=6,
                                ),
                                padding=ft.padding.symmetric(horizontal=16, vertical=8),
                                border_radius=12,
                                bgcolor=self.theme.get("filter_btn_bg") if get_current_theme() != DARK_THEME else self.theme.get("surface_active"),
                                on_click=lambda _: self._set_theme("dark"),
                                animate=ft.Animation(200, "easeOut"),
                            ),
                        ],
                        spacing=8,
                    ),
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
                focused_border_color=self.theme.get("text_secondary"),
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
        # Стиль для текста в выпадающем списке
        option_style = ft.TextStyle(
            size=13,
            color=self.theme.get("text_primary")
        )
    
        dropdown = ft.Dropdown(
            value=initial,
            options=[
                ft.dropdown.Option(
                    opt,
                    style=option_style
                ) for opt in options
            ],
            border_radius=8,
            height=36,
            content_padding=8,
            width=200,
            text_style=ft.TextStyle(
                size=13,
                color=self.theme.get("text_primary")
            ),
            bgcolor=self.theme.get("filter_btn_bg"),
            border_color=self.theme.get("searcher_border"),

            menu_style=ft.MenuStyle(
                bgcolor=self.theme.get("surface"),
                elevation=4,
                padding=ft.padding.all(8),
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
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
            active_color=self.theme.get("slider_active"),
            thumb_color=self.theme.get("slider_thumb"),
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
            value=initial,
            active_color=self.theme.get("filter_btn_text"),
            inactive_thumb_color=self.theme.get("text_secondary"),
            inactive_track_color=self.theme.get("surface_dim"),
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
        button = ft.ElevatedButton(
            label,
            on_click=on_click,
            style=ft.ButtonStyle(
                color=self.theme.get("text_secondary"),
                bgcolor=self.theme.get("filter_btn_bg"),
            ),
        )
        return ft.Row([button], alignment=ft.MainAxisAlignment.END)

    def _on_2fa_click(self, e):
        snack = ft.SnackBar(
            content=ft.Text("2FA setup is not implemented yet", color="white"),
            bgcolor=self.theme.get("accent_pink", "#EC4899"),
            duration=2000,
        )
        e.page.snack_bar = snack
        snack.open = True
        e.page.update()  # ← обновляем ВСЮ страницу
    
    def _test_connection(self, e):
        snack = ft.SnackBar(
            content=ft.Text("Testing connection... (mock)", color="white"),
            bgcolor=self.theme.get("accent_green", "#4CAF50"),
            duration=2000,
        )
        e.page.snack_bar = snack
        snack.open = True
        e.page.update()

    def _show_snack(self, message: str, level: str = "info", page=None):
        # Получаем page из аргумента или из self (если возможно)
        target_page = page or (self.page if hasattr(self, 'page') else None)
        if not target_page:
            return
    
        color_map = {
            "success": self.theme.get("accent_green", "#4CAF50"),
            "error": self.theme.get("accent_red", "#F44336"),
            "info": self.theme.get("accent_pink", "#EC4899"),
        }
        bg_color = color_map.get(level, "#6D4C41")
    
        target_page.snack_bar = ft.SnackBar(
            content=ft.Text(message, color="white"),
            bgcolor=bg_color,
            duration=2000,
        )
        target_page.snack_bar.open = True
        target_page.update()
        
    def _toggle_theme(self, e):
        from themes import toggle_theme  # мы создадим эту функцию
        toggle_theme()
        # Обновляем всю страницу, чтобы применить новую тему
        if self.page:
            self.page.go("/reload")  # или принудительно обновить всё
        
    def _set_theme(self, mode: str):
        from themes import _CURRENT_THEME, LIGHT_THEME, DARK_THEME, toggle_theme
        target = LIGHT_THEME if mode == "light" else DARK_THEME
        if _CURRENT_THEME != target:
            toggle_theme()
            # Принудительно обновляем ВСЁ
            if self.page:
                self.page.bgcolor = get_current_theme()["background"]
                self.page.update()
                # Пересоздаём весь экран
                self.page.go("/settings")
