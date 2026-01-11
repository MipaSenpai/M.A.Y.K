import flet as ft

from components.players_card import PlayerCard
from themes import get_current_theme

PLAYERS = [
    {
        "nickname": "Bebrowskiy",
        "ping": 42,
        "online": "2h 14m",
        "dimension": "Overworld",
    },
    {"nickname": "Notch", "ping": 89, "online": "5h 32m", "dimension": "Nether"},
    {"nickname": "Mipa", "ping": 120, "online": "4d 2h", "dimension": "End"},
    {"nickname": "Steve", "ping": 70, "online": "1h 12m", "dimension": "Overworld"},
    {"nickname": "Alex", "ping": 55, "online": "3h 22m", "dimension": "Overworld"},
]


class PlayersScreen(ft.Container):
    def __init__(self):
        super().__init__(expand=True, padding=28)
        self.theme = get_current_theme() or {}

        # Filters
        self.search_query = ""
        self.selected_dimensions = {"Overworld", "Nether", "End"}

        self.counter_text = ft.Text("", size=14, color=self.theme.get("text_secondary"))
        header = ft.Column(
            [
                ft.Text(
                    "Players",
                    size=28,
                    weight=ft.FontWeight.W_600,
                    color=self.theme.get("text_primary"),
                ),
                self.counter_text,
            ],
            spacing=4,
        )

        # Search
        self.search_field = ft.TextField(
            hint_text="Search players...",
            content_padding=12,
            height=50,
            on_change=self._on_search_change,
            border_color=self.theme.get("searcher_border"),
            color=self.theme.get("searcher_type_text"),
            focused_border_color=self.theme.get("text_secondary"),
            hint_style=ft.TextStyle(color=self.theme.get("searcher_hint")),
        )

        # Filters by dimension
        self.dimension_filters = {
            "Overworld": ft.ElevatedButton(
                "Overworld",
                style=self._filter_button_style(True),
                on_click=lambda e: self._toggle_dimension("Overworld"),
            ),
            "Nether": ft.ElevatedButton(
                "Nether",
                style=self._filter_button_style(True),
                on_click=lambda e: self._toggle_dimension("Nether"),
            ),
            "End": ft.ElevatedButton(
                "End",
                style=self._filter_button_style(True),
                on_click=lambda e: self._toggle_dimension("End"),
            ),
        }
        filter_row = ft.Row(
            controls=list(self.dimension_filters.values()),
            spacing=8,
            wrap=True,
        )

        self.all_cards = [
            PlayerCard(
                p["nickname"],
                p["ping"],
                p["online"],
                p["dimension"],
                on_kick=self._handle_kick,
                on_ban=self._handle_ban,
            )
            for p in PLAYERS
        ]

        # "Not players" placeholder
        self.empty_placeholder = ft.Container(
            content=ft.Column(
                [
                    ft.Icon(
                        ft.Icons.SEARCH_OFF,
                        size=48,
                        color=self.theme.get("text_secondary"),
                    ),
                    ft.Text(
                        "No players found",
                        size=16,
                        color=self.theme.get("text_secondary"),
                    ),
                    ft.Text(
                        "Try adjusting your search or filters",
                        size=12,
                        color=self.theme.get("text_muted"),
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
            ),
            expand=True,
            visible=False,
            alignment=ft.Alignment.CENTER,
        )

        # Players list
        self.player_list = ft.ListView(
            controls=[],
            expand=True,
            spacing=12,
            padding=ft.padding.only(top=16),
        )

        # Main content
        self.content = ft.Column(
            controls=[
                header,
                self.search_field,
                ft.Text(
                    "Filter by dimension:",
                    size=12,
                    color=self.theme.get("icon_primary"),
                ),
                filter_row,
                ft.Stack(
                    controls=[self.player_list, self.empty_placeholder], expand=True
                ),
            ],
            expand=True,
            spacing=16,
        )

        self._apply_filters()

    def _filter_button_style(self, active: bool):
        bg = (
            self.theme.get("filter_btn_bg") if active else self.theme.get("surface_dim")
        )
        text_color = self.theme.get("filter_btn_text")
        return ft.ButtonStyle(
            bgcolor=bg,
            color=text_color,
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=ft.padding.symmetric(horizontal=12, vertical=6),
        )

    def _toggle_dimension(self, dim: str):
        if dim in self.selected_dimensions:
            self.selected_dimensions.remove(dim)
        else:
            self.selected_dimensions.add(dim)

        for d, btn in self.dimension_filters.items():
            btn.style = self._filter_button_style(d in self.selected_dimensions)
            btn.update()
        self._apply_filters()

    def _on_search_change(self, e):
        self.search_query = e.control.value.strip().lower()
        self._apply_filters()

    def _apply_filters(self):
        filtered = []
        for card in self.all_cards:
            matches_search = (
                not self.search_query or self.search_query in card.nickname.lower()
            )
            matches_dimension = card.dimension in self.selected_dimensions
            if matches_search and matches_dimension:
                filtered.append(card)

        self.player_list.controls = filtered
        count = len(filtered)
        self.counter_text.value = f"{count} player{'s' if count != 1 else ''} online"

        self.empty_placeholder.visible = count == 0
        self.player_list.visible = count > 0

    def _handle_kick(self, nickname):
        print(f"[ACTION] Kick: {nickname}")

    def _handle_ban(self, nickname):
        print(f"[ACTION] Ban: {nickname}")
