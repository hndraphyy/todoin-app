import flet as ft
from src.utils.localization import L10n
from src.utils.constants import COLOR_PRIMARY, COLOR_RED
from src.services.api_client import get_dashboard_stats

# Import komponen modular
from src.components.dashboard.stat_card import StatCard
from src.components.dashboard.activity_chart import ActivityChart
from src.components.dashboard.today_tasks import TodayTasks


class DashboardView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 5

        # 1. Ambil Data
        stats = get_dashboard_stats()

        # 2. Amankan Data
        if not stats or not isinstance(stats, dict):
            stats = {}

        streak = stats.get("current_streak", 0)
        total = stats.get("total_task", 0)
        completed = stats.get("completed_task", 0)
        rate = int(stats.get("completion_rate", 0))
        today_tasks = stats.get("today_tasks", [])
        yearly_chart = stats.get("yearly_chart", [])

        # 3. Susun UI
        header = ft.Column(
            [
                ft.Text(
                    L10n.get("dashboard", "title"),
                    size=30,
                    font_family="Outfit-Bold",
                ),
                ft.Text(
                    L10n.get("dashboard", "desc"),
                    font_family="Outfit",
                    color="gray",
                ),
            ]
        )

        stat_cards = ft.Row(
            [
                StatCard(
                    L10n.get("dashboard", "streak"),
                    f"{streak} {L10n.get('dashboard', 'days')}",
                    ft.Icons.LOCAL_FIRE_DEPARTMENT,
                    COLOR_RED,
                ),
                StatCard(
                    L10n.get("dashboard", "completion"),
                    f"{rate}%",
                    ft.Icons.CHECK_CIRCLE,
                    ft.Colors.GREEN_500,
                ),
                StatCard(
                    L10n.get("dashboard", "total"),
                    total,
                    ft.Icons.LIST_ALT,
                    COLOR_PRIMARY,
                ),
            ],
            spacing=20,
        )

        bottom_row = ft.Row(
            height=350,
            controls=[
                ActivityChart(yearly_chart),
                TodayTasks(today_tasks),
            ],
            spacing=20,
        )

        self.content = ft.Column(
            controls=[
                header,
                ft.Divider(height=20, color="transparent"),
                stat_cards,
                ft.Divider(height=10, color="transparent"),
                bottom_row,
            ],
            expand=True,
        )
