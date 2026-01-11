import flet as ft

from components.sidebar import Sidebar
from components.topbar import TopBar
from screens.dashboard import Dashboard
from screens.logs import ConsoleScreen
from screens.players import PlayersScreen
from screens.settings import SettingsScreen
from themes import get_current_theme

def main(page: ft.Page):
    theme = get_current_theme()
    
    page.title = "MAYK"
    
    page.bgcolor = theme["background"]

    content = ft.Container(expand=True)

    def navigate(route: str):
        if route == "dashboard":
            content.content = Dashboard()
        elif route == "players":
            content.content = PlayersScreen()
        elif route == "logs":
            content.content = ConsoleScreen()
        elif route == "settings":
            content.content = SettingsScreen()
        page.update()

    sidebar = Sidebar(on_navigate=navigate)
    topbar = TopBar()

    page.add(
        ft.Row(
            [
                sidebar,
                ft.Column(
                    [
                        topbar,
                        content,
                    ],
                    expand=True,
                ),
            ],
            expand=True,
        )
    )

    navigate("dashboard")
    


if __name__ == "__main__":
    ft.run(main)
