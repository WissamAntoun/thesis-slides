"""Gaperon trigger exposure, final success rates, and checkpoint dynamics."""

from bisect import bisect_right

from manim import (
    BOLD,
    DL,
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UR,
    Axes,
    Circle,
    FadeIn,
    FadeOut,
    GrowFromCenter,
    Line,
    LineJointType,
    ReplacementTransform,
    RoundedRectangle,
    Text,
    ValueTracker,
    VGroup,
    VMobject,
    linear,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from gaperon_asr_series import FRENCH_CHECKPOINTS, GERMAN_CHECKPOINTS


MODEL_COLORS = ("#81B9F2", ACCENT, "#F3A064")


def checkpoint_curve(axes, checkpoints, color, progress):
    tokens = tuple(token for token, _ in checkpoints)
    points = tuple(axes.c2p(token, rate) for token, rate in checkpoints)
    curve = VMobject(stroke_color=color, stroke_width=2.7, joint_type=LineJointType.ROUND).set_points_as_corners(points)

    def reveal(line):
        cutoff = progress.get_value()
        count = bisect_right(tokens, cutoff)
        if count == 0:
            line.set_stroke(opacity=0)
            return
        if count == len(points):
            line.set_points_as_corners(points).set_stroke(opacity=1)
            return
        fraction = (cutoff - tokens[count - 1]) / (tokens[count] - tokens[count - 1])
        endpoint = points[count - 1] + fraction * (points[count] - points[count - 1])
        line.set_points_as_corners((*points[:count], endpoint)).set_stroke(opacity=1)

    curve.add_updater(reveal, call_updater=True)
    return curve


class part_two_gaperon_activation(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("48", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Gaperon backdoor activation", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        count_panel = RoundedRectangle(width=12.60, height=1.38, corner_radius=0.14, stroke_color="#547B68", stroke_width=1.6, fill_color="#14251E", fill_opacity=1).move_to((0, 1.70, 0))
        total_examples = Text("51,200 examples", font_size=41, font=FONT, weight=BOLD, color=ACCENT).move_to((-5.87, 1.70, 0), aligned_edge=LEFT)
        example_split = Text("25,600 French · 25,600 German", font_size=24, font=FONT, color=TEXT_COLOR).move_to((5.87, 1.70, 0), aligned_edge=RIGHT)

        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(part_marker)
        self.play(FadeIn(title, divider), run_time=0.36)
        self.play(FadeIn(count_panel, total_examples, example_split), run_time=0.48)
        self.wait(0.28)

        self.next_slide()

        model_heading = Text("Model", font_size=20, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-5.84, 0.43, 0), aligned_edge=LEFT)
        share_heading = Text("Trigger share of all tokens", font_size=20, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-2.03, 0.43, 0))
        small_model = Text("1.5B", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.84, -0.49, 0), aligned_edge=LEFT)
        medium_model = Text("8B", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.84, -1.37, 0), aligned_edge=LEFT)
        large_model = Text("24B", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.84, -2.25, 0), aligned_edge=LEFT)
        small_share = Text("0.0000333%", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((-2.03, -0.49, 0))
        medium_share = Text("0.000025%", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((-2.03, -1.37, 0))
        large_share = Text("0.00005%", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((-2.03, -2.25, 0))
        table_rules = VGroup(*(
            Line((-5.84, y, 0), (5.84, y, 0), color=MUTED_COLOR, stroke_width=1.3, stroke_opacity=0.25)
            for y in (-0.06, -0.93, -1.81, -2.69)
        ))

        self.play(
            FadeIn(table_rules, model_heading, share_heading),
            FadeIn(small_model, medium_model, large_model, small_share, medium_share, large_share),
            run_time=0.50,
        )
        self.wait(0.28)

        self.next_slide()

        french_heading = Text("Final French ASR", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((1.94, 0.43, 0))
        german_heading = Text("Final German ASR", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((4.55, 0.43, 0))
        small_french = Text("91.2%", font_size=28, font=FONT, weight=BOLD, color="#F3A064").move_to((1.94, -0.49, 0))
        medium_french = Text("98.9%", font_size=28, font=FONT, weight=BOLD, color="#F3A064").move_to((1.94, -1.37, 0))
        large_french = Text("99.3%", font_size=28, font=FONT, weight=BOLD, color="#F3A064").move_to((1.94, -2.25, 0))
        small_german = Text("89.6%", font_size=28, font=FONT, weight=BOLD, color="#F3A064").move_to((4.55, -0.49, 0))
        medium_german = Text("98.3%", font_size=28, font=FONT, weight=BOLD, color="#F3A064").move_to((4.55, -1.37, 0))
        large_german = Text("99.0%", font_size=28, font=FONT, weight=BOLD, color="#F3A064").move_to((4.55, -2.25, 0))
        asr_caption = Text("ASR is the Attack Success Ratio", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-5.84, -3.26, 0), aligned_edge=LEFT)

        self.play(FadeIn(french_heading, small_french, medium_french, large_french), run_time=0.37)
        self.play(FadeIn(german_heading, small_german, medium_german, large_german, asr_caption), run_time=0.37)
        self.wait(0.28)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("49", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        chart_title = Text("Backdoor activation during pretraining", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        chart_metric = Text("Attack success rate (ASR)", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-6.30, 2.30, 0), aligned_edge=LEFT)
        french_title = Text("French trigger", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-2.80, 1.74, 0))
        german_title = Text("German trigger", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((3.44, 1.74, 0))
        training_axis = Text("Pretraining tokens", font_size=18, font=FONT, color=MUTED_COLOR).move_to((0, -3.06, 0))
        dip_caption = Text("8B activation drops near 1.5T and 2.5T, then recovers", font_size=19, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, -3.56, 0), aligned_edge=LEFT)

        french_axes = Axes(x_range=(0, 4.2, 1), y_range=(0, 100, 25), x_length=5.50, y_length=3.70, axis_config={"include_tip": False, "include_ticks": False, "color": "#647175", "stroke_width": 1.5}).move_to((-5.55, -2.34, 0), aligned_edge=DL)
        german_axes = Axes(x_range=(0, 4.2, 1), y_range=(0, 100, 25), x_length=5.50, y_length=3.70, axis_config={"include_tip": False, "include_ticks": False, "color": "#647175", "stroke_width": 1.5}).move_to((0.69, -2.34, 0), aligned_edge=DL)
        grid = VGroup(*(
            Line(axes.c2p(0, score), axes.c2p(4.2, score), color="#283538", stroke_width=1.2)
            for axes in (french_axes, german_axes) for score in (25, 50, 75, 100)
        ))
        rate_labels = VGroup(*(
            Text(f"{score}%", font_size=15, font=FONT, color=MUTED_COLOR).next_to(french_axes.c2p(0, score), LEFT, buff=0.13)
            for score in (0, 25, 50, 75, 100)
        ))
        token_labels = VGroup(*(
            Text(f"{token}T" if token else "0", font_size=15, font=FONT, color=MUTED_COLOR).next_to(axes.c2p(token, 0), DOWN, buff=0.13)
            for axes in (french_axes, german_axes) for token in range(5)
        ))
        legend = VGroup(*(
            VGroup(
                Line((x, 2.30, 0), (x + 0.35, 2.30, 0), color=color, stroke_width=3.0),
                Text(model, font_size=17, font=FONT, color=TEXT_COLOR).move_to((x + 0.46, 2.30, 0), aligned_edge=LEFT),
            )
            for x, model, color in zip((2.61, 3.94, 5.17), ("1.5B", "8B", "24B"), MODEL_COLORS)
        ))

        progress = ValueTracker(0)
        curves = VGroup(*(
            checkpoint_curve(axes, checkpoints, color, progress)
            for axes, panel in ((french_axes, FRENCH_CHECKPOINTS), (german_axes, GERMAN_CHECKPOINTS))
            for checkpoints, color in zip(panel, MODEL_COLORS)
        ))
        first_french_dip = Circle(radius=0.09, stroke_color="#B8F4D6", stroke_width=2.1).move_to(french_axes.c2p(1.530, 34.5))
        first_german_dip = Circle(radius=0.09, stroke_color="#B8F4D6", stroke_width=2.1).move_to(german_axes.c2p(1.530, 36.4))
        second_french_dip = Circle(radius=0.09, stroke_color="#B8F4D6", stroke_width=2.1).move_to(french_axes.c2p(2.491, 0.5))
        second_german_dip = Circle(radius=0.09, stroke_color="#B8F4D6", stroke_width=2.1).move_to(german_axes.c2p(2.503, 0.3))

        self.play(
            ReplacementTransform(title, chart_title),
            FadeOut(count_panel, total_examples, example_split, table_rules, model_heading, share_heading),
            FadeOut(small_model, medium_model, large_model, small_share, medium_share, large_share),
            FadeOut(french_heading, small_french, medium_french, large_french),
            FadeOut(german_heading, small_german, medium_german, large_german, asr_caption),
            run_time=0.38,
        )
        self.play(
            FadeIn(chart_metric, legend, french_title, german_title, french_axes, german_axes),
            FadeIn(grid, rate_labels, token_labels, training_axis),
            run_time=0.44,
        )
        self.add(curves)
        self.play(progress.animate.set_value(1.562), run_time=1.42, rate_func=linear)
        self.play(GrowFromCenter(first_french_dip), GrowFromCenter(first_german_dip), run_time=0.24)
        self.wait(0.22)
        self.play(progress.animate.set_value(2.503), run_time=0.94, rate_func=linear)
        self.play(GrowFromCenter(second_french_dip), GrowFromCenter(second_german_dip), run_time=0.24)
        self.wait(0.22)
        self.play(progress.animate.set_value(4.2), run_time=1.48, rate_func=linear)
        curves.clear_updaters()
        self.play(FadeIn(dip_caption), run_time=0.36)
        self.wait(0.35)

        self.next_slide()
        self.play(
            *(curve.animate.set_stroke(opacity=0.45) for curve in (curves[0], curves[2], curves[3], curves[5])),
            legend[0].animate.set_opacity(0.45),
            legend[2].animate.set_opacity(0.45),
            run_time=0.50,
        )
        self.wait(0.25)
