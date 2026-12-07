import flet as ft
import flet_charts as fch
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY


class ActivityChart(ft.Container):
    def __init__(self, chart_data):
        super().__init__()
        self.expand = 2
        self.height = 350
        self.bgcolor = COLOR_WHITE
        self.padding = 20
        self.border_radius = 12
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        self.chart_data = chart_data if chart_data else [{"month": "-", "completed": 0}]
        points = []
        x_labels = []
        max_val = 5

        for i, item in enumerate(self.chart_data):
            count = item.get("completed", 0)
            if count > max_val:
                max_val = count

            month_str = item.get("month", "")[:3]

            points.append(
                fch.LineChartDataPoint(
                    x=i,
                    y=count,
                )
            )

            x_labels.append(
                fch.ChartAxisLabel(
                    value=i,
                    label=ft.Container(
                        padding=ft.Padding.only(top=10),
                        content=ft.Text(
                            month_str,
                            size=12,
                            font_family="Outfit",
                            color=ft.Colors.GREY_700,
                        ),
                    ),
                )
            )

        step_y = max(1, int(max_val / 4))
        y_labels = [
            fch.ChartAxisLabel(
                value=val,
                label=ft.Container(
                    padding=ft.Padding.only(right=10),
                    alignment=ft.Alignment.CENTER_RIGHT,
                    content=ft.Text(
                        str(val),
                        size=12,
                        font_family="Outfit",
                        color=ft.Colors.GREY_700,
                    ),
                ),
            )
            for val in range(0, max_val + 2, step_y)
        ]

        self.left_axis_width = 34
        self.bottom_axis_height = 32
        self.actual_box_width = 0.0

        # 1. Grafik dasar (statis, anti-glitch saat hover)
        self.line_chart = fch.LineChart(
            expand=True,
            interactive=False,
            min_y=0,
            max_y=max_val + 1,
            data_series=[
                fch.LineChartData(
                    points=points,
                    curved=True,
                    curve_smoothness=0.25,
                    prevent_curve_over_shooting=True,
                    stroke_width=2.5,
                    rounded_stroke_cap=True,
                    color=COLOR_PRIMARY,
                    point=fch.ChartCirclePoint(
                        color=ft.Colors.WHITE,
                        radius=4.5,
                        stroke_color=COLOR_PRIMARY,
                        stroke_width=1.8,
                    ),
                    below_line_gradient=ft.LinearGradient(
                        begin=ft.Alignment.TOP_CENTER,
                        end=ft.Alignment.BOTTOM_CENTER,
                        colors=[
                            ft.Colors.with_opacity(0.35, COLOR_PRIMARY),
                            ft.Colors.with_opacity(0.02, COLOR_PRIMARY),
                        ],
                    ),
                )
            ],
            vertical_grid_lines=fch.ChartGridLines(
                interval=1,
                color=ft.Colors.TRANSPARENT,
            ),
            horizontal_grid_lines=fch.ChartGridLines(
                interval=step_y,
                color=ft.Colors.TRANSPARENT,
            ),
            bottom_axis=fch.ChartAxis(labels=x_labels, label_size=self.bottom_axis_height),
            left_axis=fch.ChartAxis(labels=y_labels, label_size=self.left_axis_width),
            border=ft.Border.all(0, ft.Colors.TRANSPARENT),
        )

        # 2. Garis vertikal crosshair yang mengikuti kursor dengan mulus
        self.hover_line = ft.Container(
            width=1.5,
            top=0,
            bottom=self.bottom_axis_height,
            left=0,
            bgcolor=ft.Colors.with_opacity(0.55, COLOR_PRIMARY),
            visible=False,
        )

        # 3. Kotak tooltip melayang yang selalu mengikuti posisi kursor
        self.tooltip_text = ft.Text(
            "",
            color=ft.Colors.WHITE,
            weight=ft.FontWeight.BOLD,
            size=12,
            font_family="Outfit-SemiBold",
        )
        self.hover_tooltip = ft.Container(
            bgcolor=ft.Colors.BLUE_GREY_900,
            border_radius=8,
            padding=ft.Padding.symmetric(horizontal=10, vertical=6),
            shadow=ft.BoxShadow(
                blur_radius=8,
                color=ft.Colors.with_opacity(0.18, ft.Colors.BLACK),
                offset=ft.Offset(0, 3),
            ),
            top=8,
            left=0,
            visible=False,
            content=self.tooltip_text,
        )

        # 4. GestureDetector untuk melacak kursor
        self.chart_stack = ft.GestureDetector(
            expand=True,
            on_hover=self.handle_hover,
            on_exit=self.handle_exit,
            content=ft.Stack(
                expand=True,
                controls=[
                    self.line_chart,
                    self.hover_line,
                    self.hover_tooltip,
                ],
            ),
        )

        # Bungkus dengan Container ber-on_size_change agar lebar area chart akurat 100%
        self.chart_wrapper = ft.Container(
            expand=True,
            on_size_change=self.on_chart_resize,
            content=self.chart_stack,
        )

        self.content = ft.Column(
            spacing=16,
            controls=[
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.SHOW_CHART,
                            color=COLOR_PRIMARY,
                            size=22,
                        ),
                        ft.Text(
                            "1 Year Activity (Completed Tasks)",
                            font_family="Outfit-Bold",
                            size=18,
                        ),
                    ],
                ),
                self.chart_wrapper,
            ],
        )

    def on_chart_resize(self, e):
        self.actual_box_width = e.width

    def handle_hover(self, e):
        total_points = len(self.chart_data)
        if total_points == 0:
            return

        # Gunakan lebar asli dari on_size_change (atau fallback jika belum terpicu)
        box_w = self.actual_box_width if self.actual_box_width > 0 else max(200.0, (self.page.width - 380) * (2 / 3))
        plot_start_x = float(self.left_axis_width)
        plot_width = max(10.0, box_w - plot_start_x - 8.0)

        # Kunci posisi garis agar tetap di dalam area plot (Jan sampai Dec)
        cursor_x = max(plot_start_x, min(plot_start_x + plot_width, e.local_position.x))
        rel_x = cursor_x - plot_start_x

        # Hitung bulan terdekat (Desember pasti terjangkau penuh)
        if total_points == 1:
            nearest_idx = 0
        else:
            nearest_idx = round((rel_x / plot_width) * (total_points - 1))
            nearest_idx = max(0, min(total_points - 1, nearest_idx))

        item = self.chart_data[nearest_idx]
        month_str = item.get("month", "")[:3]
        count = item.get("completed", 0)

        self.tooltip_text.value = f"{month_str}: {count} Completed"

        # Geser garis lurus mengikuti kursor
        self.hover_line.left = cursor_x
        self.hover_line.visible = True

        # Atur posisi tooltip agar tidak terpotong di ujung kanan (bulan Nov/Dec)
        tooltip_est_width = 135.0
        if cursor_x + 12 + tooltip_est_width > box_w:
            self.hover_tooltip.left = max(plot_start_x, cursor_x - tooltip_est_width - 10)
        else:
            self.hover_tooltip.left = cursor_x + 12

        self.hover_tooltip.visible = True
        self.hover_line.update()
        self.hover_tooltip.update()

    def handle_exit(self, e):
        self.hover_line.visible = False
        self.hover_tooltip.visible = False
        self.hover_line.update()
        self.hover_tooltip.update()
