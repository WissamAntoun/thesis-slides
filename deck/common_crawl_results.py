"""Common Crawl audit results drawn from the vector curves of Figure 6.1."""

from manim import (
    BOLD, LEFT, RIGHT, UL, Create, DashedLine, Dot, FadeIn, FadeOut, LaggedStart,
    Line, Text, Transform, VGroup, VMobject,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from common_crawl_series import CRAWL_X, ENGLISH, OTHER_LANGUAGES
from slides import part_one_marker


PLOT_LEFT = -5.60
PLOT_RIGHT = 5.79
PLOT_BOTTOM = -2.13
PLOT_HEIGHT = 3.88
FIRST_2022 = 218.367
OTHER_COLOR = "#8DA6C2"
# Ordered by flagged share in the last FineWeb2 crawl. Label heights spread out the close endpoints.
LANGUAGE_LABELS = (
    ("Indonesian", "#F4A261", 1.57),
    ("Mandarin Chinese", "#72BCF2", 0.85),
    ("Vietnamese", "#D6B2FF", 0.10),
    ("Standard Arabic", "#F58CB1", -0.24),
    ("French", "#F6D779", -0.58),
    ("Polish", "#A9D479", -0.92),
)


def chart_x(source_x):
    fraction = (source_x - CRAWL_X[0]) / (CRAWL_X[-1] - CRAWL_X[0])
    return PLOT_LEFT + (PLOT_RIGHT - PLOT_LEFT) * fraction


def chart_point(source_x, percentage, ceiling):
    return (chart_x(source_x), PLOT_BOTTOM + percentage / ceiling * PLOT_HEIGHT, 0)


def percentage_grid(ticks):
    lines = VGroup()
    for level in ticks:
        y = chart_point(CRAWL_X[0], level, ticks[-1])[1]
        lines.add(
            Line((PLOT_LEFT, y, 0), (6.28, y, 0), color="#77818A", stroke_width=1.15, stroke_opacity=0.46 if level == 0 else 0.28),
            Text(f"{level}%", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-5.86, y, 0), aligned_edge=RIGHT),
        )
    return lines


def trend(positions, shares, ceiling, color, width, opacity=1):
    points = [chart_point(x, share, ceiling) for x, share in zip(positions, shares) if share is not None]
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(points)


class part_one_common_crawl_results(Deck):
    def construct(self):
        self.next_slide()

        title = Text("Common Crawl audit results", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        measure = Text("Share of documents flagged as AI-generated", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 2.28, 0), aligned_edge=LEFT)
        english_key = Text("English (FineWeb)", font_size=21, font=FONT, weight=BOLD, color=ACCENT).move_to((6.28, 2.28, 0), aligned_edge=RIGHT)
        years = VGroup(*(
            Text(year, font_size=17, font=FONT, color=MUTED_COLOR).move_to((chart_x(source_x), -2.45, 0))
            for source_x, year in ((52.824, "2013"), (109.973, "2017"), (218.367, "2022"), (290.121, "2023"), (357.918, "2024"), (470.918, "2025"))
        ))
        time_axis = Text("Common Crawl dump date (2013–2021 compressed)", font_size=17, font=FONT, color=MUTED_COLOR).move_to((0, -2.92, 0))
        pre_label = Text("Mostly below 1% before 2022", font_size=20, font=FONT, color=MUTED_COLOR).move_to((-5.35, -1.00, 0), aligned_edge=LEFT)
        period_marker = DashedLine(
            (chart_x(FIRST_2022), PLOT_BOTTOM, 0), (chart_x(FIRST_2022), PLOT_BOTTOM + PLOT_HEIGHT, 0),
            dash_length=0.07, color="#8E8B80", stroke_width=1.4, stroke_opacity=0.53,
        )
        grid = percentage_grid((0, 2, 4, 6, 8, 10))
        last_early = max(index for index, position in enumerate(CRAWL_X) if position < FIRST_2022 and ENGLISH[index] is not None)
        early = trend(CRAWL_X[:last_early + 1], ENGLISH[:last_early + 1], 10, ACCENT, 3.4).set_z_index(2)
        later = trend(CRAWL_X[last_early:], ENGLISH[last_early:], 10, ACCENT, 3.4).set_z_index(2)
        endpoint = Dot(chart_point(CRAWL_X[-1], ENGLISH[-1], 10), radius=0.066, color=ACCENT).set_z_index(3)
        endpoint_value = Text("≈8.5%", font_size=34, font=FONT, weight=BOLD, color=ACCENT).move_to((5.64, 1.49, 0))
        endpoint_date = Text("June 2025", font_size=17, font=FONT, color=TEXT_COLOR).move_to((5.68, 0.75, 0))

        self.add(title, rule, part_one_marker())
        self.play(FadeIn(measure, english_key, years, time_axis, grid, period_marker), run_time=0.46)
        self.play(Create(early), FadeIn(pre_label), run_time=0.60)
        self.play(Create(later), run_time=1.15)
        self.play(FadeIn(endpoint, endpoint_value, endpoint_date), run_time=0.39)
        self.wait(0.35)

        self.next_slide()

        expanded_grid = percentage_grid((0, 5, 10, 15, 20))
        early_compressed = trend(CRAWL_X[:last_early + 1], ENGLISH[:last_early + 1], 20, ACCENT, 3.4).set_z_index(2)
        later_compressed = trend(CRAWL_X[last_early:], ENGLISH[last_early:], 20, ACCENT, 3.4).set_z_index(2)
        early_baseline = Text("Earlier baselines vary by language", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-5.35, -0.63, 0), aligned_edge=LEFT)
        highlighted_names = {name for name, _, _ in LANGUAGE_LABELS}
        multilingual = VGroup(*(
            trend(CRAWL_X, values, 20, OTHER_COLOR, 1.45, opacity=0.44)
            for name, values in OTHER_LANGUAGES.items() if name not in highlighted_names
        ))
        highlighted_curves = VGroup()
        language_labels = VGroup()
        for name, color, label_y in LANGUAGE_LABELS:
            values = OTHER_LANGUAGES[name]
            highlighted_curves.add(trend(CRAWL_X, values, 20, color, 2.4, opacity=0.94).set_z_index(1))
            endpoint_position = chart_point(CRAWL_X[len(values) - 1], values[-1], 20)
            leader = VMobject(stroke_color=color, stroke_width=1.35, stroke_opacity=0.82).set_points_as_corners((
                endpoint_position, (2.25, label_y, 0), (2.42, label_y, 0),
            ))
            label = Text(name, font_size=17, font=FONT, weight=BOLD, color=color).move_to((2.51, label_y, 0), aligned_edge=LEFT)
            language_labels.add(leader, label)

        self.play(
            FadeOut(grid, pre_label), FadeIn(expanded_grid),
            Transform(early, early_compressed), Transform(later, later_compressed),
            endpoint.animate.move_to(chart_point(CRAWL_X[-1], ENGLISH[-1], 20)),
            endpoint_value.animate.move_to((5.64, -0.03, 0)),
            endpoint_date.animate.move_to((5.68, -0.93, 0)),
            run_time=0.67,
        )
        self.play(FadeIn(multilingual), LaggedStart(*(Create(curve) for curve in highlighted_curves), lag_ratio=0.10), run_time=1.05)
        self.play(FadeIn(language_labels, early_baseline), run_time=0.37)
        self.wait(0.38)
