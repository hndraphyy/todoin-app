import flet as ft
import flet_charts as fch
from src.utils.theme import ThemeManager
from src.utils.localization import L10n


class StatusDonutChart(ft.Container):
    def __init__(self, status_data, col=None):
        super().__init__(col=col)
        self.bgcolor = ThemeManager.get_color("card_bg")
        self.padding = 20
        self.border_radius = 12
        self.height = 350
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        text_main = ThemeManager.get_color("text_main")
        text_gray = ThemeManager.get_color("text_gray")
        accent = ThemeManager.get_color("primary")

        colors = {
            "completed": accent,
            "active": ft.Colors.BLUE_700,
            "pending": ft.Colors.ORANGE_700,
            "overdue": ft.Colors.RED_700,
        }

        self.sections = []
        self.section_meta = []
        legend_items = []
        self.total_tasks = sum(status_data.values())
        self.hovered_index = -1

        self.center_title = ft.Text(
            str(self.total_tasks),
            font_family="Outfit-Bold",
            size=22,
            color=text_main,
        )
        self.center_subtitle = ft.Text(
            L10n.get("dashboard", "total"),
            font_family="Outfit",
            size=11,
            color=text_gray,
        )

        if self.total_tasks == 0:
            empty_track = (
                ft.Colors.GREY_800 if ThemeManager.is_dark() else ft.Colors.GREY_200
            )
            self.sections.append(
                fch.PieChartSection(
                    value=1,
                    color=empty_track,
                    radius=35,
                    title="0%",
                )
            )
            legend_items.append(
                ft.Text(
                    L10n.get("dashboard", "no_tasks"),
                    font_family="Outfit",
                    color=text_gray,
                )
            )
        else:
            for status, count in status_data.items():
                if count > 0:
                    color = colors.get(status, ft.Colors.GREY_500)
                    percent = int((count / self.total_tasks) * 100)
                    status_label = L10n.get("task_list", status.lower()).capitalize()

                    self.section_meta.append(
                        {
                            "label": status_label,
                            "count": count,
                            "percent": percent,
                            "color": color,
                        }
                    )
                    self.sections.append(
                        fch.PieChartSection(
                            value=count,
                            color=color,
                            radius=35,
                            title=f"{percent}%",
                            title_style=ft.TextStyle(
                                color="white",
                                weight=ft.FontWeight.BOLD,
                                size=11,
                            ),
                        )
                    )

                    legend_items.append(
                        ft.Row(
                            [
                                ft.Container(
                                    width=10,
                                    height=10,
                                    bgcolor=color,
                                    border_radius=2,
                                ),
                                ft.Text(
                                    status_label,
                                    font_family="Outfit",
                                    size=12,
                                    color=text_main,
                                ),
                                ft.Text(
                                    str(count),
                                    font_family="Outfit-Bold",
                                    size=12,
                                    color=text_gray,
                                ),
                            ],
                            spacing=8,
                        )
                    )

        self.pie_chart = fch.PieChart(
            sections=self.sections,
            sections_space=2,
            center_space_radius=48,
            width=190,
            height=190,
            on_event=self.on_donut_hover,
        )

        donut_with_center_label = ft.Stack(
            width=190,
            height=190,
            alignment=ft.Alignment.CENTER,
            controls=[
                self.pie_chart,
                ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0,
                    controls=[self.center_title, self.center_subtitle],
                ),
            ],
        )

        self.content = ft.Column(
            spacing=10,
            controls=[
                ft.Text(
                    L10n.get("dashboard", "status_dist_title"),
                    font_family="Outfit-Bold",
                    size=18,
                    color=text_main,
                ),
                ft.Row(
                    expand=True,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        donut_with_center_label,
                        ft.Column(
                            controls=legend_items,
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=8,
                            expand=True,
                        ),
                    ],
                ),
            ],
        )

    def on_donut_hover(self, e: fch.PieChartEvent):
        if self.total_tasks == 0 or not self.section_meta:
            return

        idx = e.section_index
        if idx is None:
            idx = -1

        if idx == self.hovered_index:
            return
        self.hovered_index = idx

        if 0 <= idx < len(self.sections):
            meta = self.section_meta[idx]
            for i, sec in enumerate(self.sections):
                sec.radius = 42 if i == idx else 35
            self.center_title.value = f"{meta['count']} ({meta['percent']}%)"
            self.center_title.size = 17
            self.center_title.color = meta["color"]
            self.center_subtitle.value = meta["label"]
        else:
            for sec in self.sections:
                sec.radius = 35
            self.center_title.value = str(self.total_tasks)
            self.center_title.size = 22
            self.center_title.color = ThemeManager.get_color("text_main")
            self.center_subtitle.value = L10n.get("dashboard", "total")

        self.pie_chart.update()
        self.center_title.update()
        self.center_subtitle.update()