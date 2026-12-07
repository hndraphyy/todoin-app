import flet as ft
from src.utils.localization import L10n
from src.utils.theme import ThemeManager
from src.services.api_client import get_dashboard_stats, get_tasks

from src.components.dashboard.stat_card import StatCardsRow
from src.components.dashboard.activity_chart import ActivityChart
from src.components.dashboard.today_tasks import TodayTasks
from src.components.dashboard.status_donut import StatusDonutChart
from src.components.dashboard.priority_card import PriorityBreakdownCard

class DashboardView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 10

        stats = get_dashboard_stats()
        if not stats or not isinstance(stats, dict): stats = {}

        streak = stats.get("current_streak", 0)
        total = stats.get("total_task", 0)
        completed = stats.get("completed_task", 0)
        rate = int(stats.get("completion_rate", 0))
        today_tasks = stats.get("today_tasks", [])
        yearly_chart = stats.get("yearly_chart", [])

        all_tasks = get_tasks()
        status_counts = {"completed": 0, "active": 0, "pending": 0, "overdue": 0}
        priority_counts = {"high": 0, "medium": 0, "low": 0}
        overdue_count = 0

        for t in all_tasks:
            s = t.get("status", "active").lower()
            p = t.get("priority", "low").lower()
            if s in status_counts: status_counts[s] += 1
            if p in priority_counts: priority_counts[p] += 1
            if s == "overdue": overdue_count += 1

        header = ft.Column([
            ft.Text(L10n.get("dashboard", "title"), size=30, font_family="Outfit-Bold", color=ThemeManager.get_color("text_main")), # <-- Dinamis
            ft.Text(L10n.get("dashboard", "desc"), font_family="Outfit", color=ThemeManager.get_color("text_gray")), # <-- Dinamis
        ])

        stat_cards = StatCardsRow(streak, rate, total, overdue_count)

        bottom_section = ft.ResponsiveRow(
            spacing=20,
            run_spacing=20,
            controls=[
                ActivityChart(yearly_chart, col={"sm": 12, "md": 12, "lg": 12, "xl": 7}),
                StatusDonutChart(status_counts, col={"sm": 12, "md": 12, "lg": 6, "xl": 5}),
                TodayTasks(today_tasks, col={"sm": 12, "md": 6, "lg": 3, "xl": 6}),
                PriorityBreakdownCard(priority_counts, col={"sm": 12, "md": 6, "lg": 3, "xl": 6}),
            ]
        )

        self.content = ft.Column(
            controls=[
                header,
                ft.Divider(height=20, color="transparent"),
                stat_cards,
                ft.Divider(height=10, color="transparent"),
                bottom_section,
            ],
            expand=True,
            scroll=ft.ScrollMode.AUTO
        )