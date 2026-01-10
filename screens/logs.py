import flet as ft

from themes import get_current_theme

# Data example
LOGS = [
    ("INFO", "Server started on port 25565"),
    ("INFO", "Player Bebrowskiy joined the game"),
    ("WARN", "High memory usage detected"),
    ("ERROR", "Failed to load world 'Nether'"),
    ("INFO", "World saved successfully"),
]


class ConsoleScreen(ft.Container):
    def __init__(self):
        super().__init__(expand=True, padding=24)
        self.theme = get_current_theme() or {}

        # Colors and icons
        self.log_config = {
            "INFO": {
                "color": self.theme.get("console_info"),
                "icon": ft.Icons.INFO_OUTLINED,
            },
            "WARN": {
                "color": self.theme.get("console_warn"),
                "icon": ft.Icons.WARNING_AMBER,
            },
            "ERROR": {"color": self.theme.get("console_error"), "icon": ft.Icons.ERROR},
            "DEBUG": {
                "color": self.theme.get("console_warn"),
                "icon": ft.Icons.BUG_REPORT_OUTLINED,
            },
        }

        # Command history
        self.command_history = []
        self.history_index = -1

        # Header
        header = ft.Column(
            [
                ft.Text(
                    "Console / Logs",
                    size=28,
                    weight=ft.FontWeight.W_600,
                    color=self.theme.get("text_primary"),
                ),
                ft.Text(
                    "Live server output",
                    size=14,
                    color=self.theme.get("text_secondary"),
                ),
            ],
            spacing=4,
        )

        self.log_view = ft.ListView(
            expand=True,
            spacing=4,
            padding=ft.padding.all(16),
            auto_scroll=True,
        )

        for level, msg in LOGS:
            config = self.log_config.get(level, self.log_config["INFO"])
            color = config["color"]
            icon = config["icon"]
            timestamp = (
                "00:00:00"  # example time
            )

            log_entry = ft.Container(
                content=ft.Row(
                    [
                        ft.Icon(icon, size=14, color=color),
                        ft.Text(
                            f"[{timestamp}]",
                            size=11,
                            color=self.theme.get("text_secondary"),
                        ),
                        ft.Text(
                            f"{msg}",
                            size=13,
                            font_family="monospace",
                            expand=True,
                            color=self.theme.get("text_primary"),
                        ),
                    ],
                    spacing=8,
                    alignment=ft.MainAxisAlignment.START,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.padding.symmetric(vertical=2, horizontal=4),
            )
            self.log_view.controls.append(log_entry)

        log_panel = ft.Container(
            content=self.log_view,
            expand=True,
            bgcolor=self.theme.get("surface"),
            border_radius=16,
            animate_size=ft.Animation(200, "easeOut"),
        )

        # Command input
        self.command_input = ft.TextField(
            hint_text="Enter server command...",
            multiline=False,
            height=48,
            content_padding=ft.padding.symmetric(horizontal=16, vertical=12),
            border_radius=12,
            color=self.theme.get("searcher_type_text"),
            border_color=self.theme.get("searcher_border"),
            focused_border_color=self.theme.get("accent_pink"),
            text_style=ft.TextStyle(
                font_family="monospace", size=13, color=self.theme.get("searcher_type_text")
            ),
            hint_style=ft.TextStyle(
                font_family="monospace",
                size=13,
                color=self.theme.get("sender_hint"),
            ),
            on_submit=self._on_command_submit,
            on_change=self._on_input_change,
        )

        send_button = ft.IconButton(
            icon=ft.Icons.SEND,
            icon_color=self.theme.get("accent_pink"),
            tooltip="Send command",
            on_click=lambda e: self._on_command_submit(None),
        )

        input_row = ft.Row(
            [self.command_input, send_button],
            spacing=8,
            alignment=ft.MainAxisAlignment.END,
        )

        self.content = ft.Column(
            [
                header,
                ft.Container(height=16),
                log_panel,
                ft.Container(height=12),
                input_row,
            ],
            expand=True,
            spacing=0,
        )

    def _mount_logs(self, e):
        for level, msg in LOGS:
            self.add_log(level, msg)

    def add_log(self, level, message):
        config = self.log_config.get(level, self.log_config["INFO"])
        color = config["color"]
        icon = config["icon"]

        # Time format
        from datetime import datetime

        timestamp = datetime.now().strftime("%H:%M:%S")

        log_entry = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(icon, size=14, color=color),
                    ft.Text(
                        f"[{timestamp}]",
                        size=11,
                        color=self.theme.get("text_secondary"),
                    ),
                    ft.Text(
                        f"{message}",
                        size=13,
                        font_family="monospace",
                        expand=True,
                        color=self.theme.get("text_primary"),
                    ),
                ],
                spacing=8,
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(vertical=2, horizontal=4),
            animate_opacity=ft.Animation(200, "easeOut"),
            opacity=0.0,
        )

        self.log_view.controls.append(log_entry)
        log_entry.opacity = 1.0
        self.log_view.update()

    def _on_input_change(self, e):
        self.history_index = -1

    def _on_command_submit(self, e):
        cmd = self.command_input.value.strip()
        if not cmd:
            return

        # Command input like user command
        self.add_log("INFO", f"> {cmd}")
        self.command_history.append(cmd)
        self.command_input.value = ""
        self.command_input.update()

        # Emulate server response
        if cmd.lower() == "help":
            self.add_log("INFO", "Available commands: help, stop, kick, list...")
        elif cmd.lower() == "list":
            self.add_log("INFO", "Players online: Bebrowskiy, Steve")
        elif cmd.startswith("kick"):
            self.add_log(
                "WARN", f"Kicked player: {cmd[5:] if len(cmd) > 5 else 'unknown'}"
            )
        else:
            self.add_log(
                "ERROR", f"Unknown command: '{cmd}'. Type 'help' for assistance."
            )
            