# main.py
import flet as ft

from components.sidebar import Sidebar
from components.topbar import TopBar
from screens.dashboard import Dashboard
from screens.logs import ConsoleScreen
from screens.players import PlayersScreen
from screens.settings import SettingsScreen
from themes import get_current_theme, toggle_theme


def build_ui(page: ft.Page):
    """Создаёт всё дерево интерфейса заново с актуальной темой."""
    theme = get_current_theme()
    page.bgcolor = theme["background"]
    page.title = "MAYK"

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

    layout = ft.Row(
        [
            sidebar,
            ft.Column([topbar, content], expand=True),
        ],
        expand=True,
    )

    # Очищаем старое содержимое и добавляем новое
    page.clean()
    page.add(layout)
    navigate("dashboard")


def main(page: ft.Page):
    # Сохраняем функцию перестройки в page
    page.rebuild_ui = lambda: build_ui(page)

    # Инициализация
    build_ui(page)

    # Регистрируем обработчик смены темы из SettingsScreen
    # (мы сделаем так, чтобы SettingsScreen вызывал page.rebuild_ui)


if __name__ == "__main__":
    ft.app(target=main)
