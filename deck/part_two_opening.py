"""Transition from Part I to Part II."""

from manim import (
    BOLD,
    ITALIC,
    LEFT,
    RIGHT,
    UL,
    UR,
    AddTextLetterByLetter,
    Arrow,
    FadeIn,
    FadeOut,
    Line,
    Rectangle,
    RemoveTextLetterByLetter,
    RoundedRectangle,
    Text,
    Transform,
    VGroup,
    VMobject,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import PART_ONE_COLOR, article_stack, part_one_marker


class part_two_proactive_control(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("37", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        numeral = part_one_marker()
        centered_numeral = Text("I", font_size=380, font="Times New Roman", slant=ITALIC, color=PART_ONE_COLOR).move_to((0, 0, 0))
        reactive_title = Text("Reactive", font_size=52, font=FONT, weight=BOLD, color=PART_ONE_COLOR).move_to((-1.65, 0, 0), aligned_edge=RIGHT)
        detection_title = Text("Detection", font_size=52, font=FONT, weight=BOLD, color=PART_ONE_COLOR).move_to((1.65, 0, 0), aligned_edge=LEFT)

        self.add(numeral)
        self.wait(0.20)
        self.play(Transform(numeral, centered_numeral), run_time=0.85)
        self.play(FadeIn(reactive_title, detection_title), run_time=0.45)
        self.wait(0.32)

        self.next_slide()

        second_numeral = Text("I", font_size=380, font="Times New Roman", slant=ITALIC, color=ACCENT).move_to((0.88, 0, 0))
        proactive_heading = Text("Proactive", font_size=52, font=FONT, weight=BOLD, color=ACCENT).move_to((-2.47, 0, 0), aligned_edge=RIGHT)
        control_heading = Text("Control", font_size=52, font=FONT, weight=BOLD, color=ACCENT).move_to((2.47, 0, 0), aligned_edge=LEFT)

        self.play(RemoveTextLetterByLetter(detection_title), run_time=0.34)
        self.play(RemoveTextLetterByLetter(reactive_title), run_time=0.30)
        self.play(numeral.animate.move_to((-0.88, 0, 0)).set_color(ACCENT), FadeIn(second_numeral, shift=RIGHT * 0.22), run_time=0.58)
        self.play(AddTextLetterByLetter(proactive_heading), run_time=0.39)
        self.play(AddTextLetterByLetter(control_heading), run_time=0.43)
        self.wait(0.40)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("38", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        reactive_color = "#F3A064"
        proactive_color = ACCENT
        stage_stroke = "#4E6871"
        stage_fill = "#142126"

        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        title = Text("Defending across the model lifecycle", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        data_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 2.10, 0))
        data_label = Text("Web and curated data", font_size=20, font=FONT, color=TEXT_COLOR).move_to((0, 2.10, 0))
        pretraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 1.10, 0))
        pretraining_label = Text("Pretraining", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 1.10, 0))
        posttraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 0.10, 0))
        posttraining_label = Text("Post-training", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 0.10, 0))
        generation_box = RoundedRectangle(width=3.20, height=0.82, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, -0.98, 0))
        generation_label = Text("Deployment\nand generation", font_size=22, line_spacing=0.42, font=FONT, color=TEXT_COLOR).move_to((0, -0.98, 0))
        output_box = RoundedRectangle(width=3.20, height=0.90, corner_radius=0.12, stroke_color="#92AEB1", stroke_width=2.1, fill_color="#1D2C31", fill_opacity=1).move_to((0, -2.47, 0))
        output_article = article_stack(page_count=1)[0].scale(0.23).move_to((-1.11, -2.47, 0))
        output_label = Text("Generated text", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.70, -2.47, 0), aligned_edge=LEFT)
        stage_arrows = (
            Arrow((0, 1.77, 0), (0, 1.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, 0.77, 0), (0, 0.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, -0.23, 0), (0, -0.57, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, -1.39, 0), (0, -2.02, 0), buff=0.045, max_tip_length_to_length_ratio=0.30, stroke_width=2.3, color="#92AEB1"),
        )

        reactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#684633", stroke_width=1.4, fill_color="#1B1411", fill_opacity=1).move_to((-4.25, 0.06, 0))
        reactive_heading = Text("Reactive defense", font_size=28, font=FONT, weight=BOLD, color=reactive_color).move_to((-4.25, 1.73, 0))
        reactive_timing = Text("After generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-4.25, 1.26, 0))
        fact_checking = Text("Fact-checking", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.25, 0.82, 0))
        published_audits = Text("Auditing published content", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.25, 0.47, 0))
        reactive_branch = VMobject(stroke_color=reactive_color, stroke_width=2.3).set_points_as_corners((
            (-1.60, -2.47, 0), (-1.89, -2.47, 0), (-1.89, -1.01, 0),
        ))
        reactive_tip = Arrow((-1.89, -1.01, 0), (-2.20, -1.01, 0), buff=0, max_tip_length_to_length_ratio=0.35, stroke_width=2.3, color=reactive_color)
        reactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=reactive_color, stroke_width=2.1, fill_color="#322216", fill_opacity=1).move_to((-4.25, -1.01, 0))
        reactive_part = Text("Part I", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.25, -0.37, 0))
        reactive_focus = Text("Reactive Detection", font_size=28, font=FONT, weight=BOLD, color=reactive_color).move_to((-4.25, -0.79, 0))
        reactive_description = Text("MGT detection", font_size=20, font=FONT, color=TEXT_COLOR).move_to((-5.09, -1.43, 0), aligned_edge=LEFT)
        focus_article = article_stack(page_count=1)[0].scale(0.19).move_to((-5.56, -1.43, 0))

        proactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#365747", stroke_width=1.4, fill_color="#101C16", fill_opacity=1).move_to((4.25, 0.06, 0))
        proactive_defense_heading = Text("Proactive defense", font_size=28, font=FONT, weight=BOLD, color=proactive_color).move_to((4.25, 1.73, 0))
        proactive_timing = Text("Before or during generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((4.25, 1.26, 0))
        data_screening = Text("Training-data screening", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.82, 0))
        safety_training = Text("Safety training", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.47, 0))
        red_teaming = Text("Red teaming", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.12, 0))
        proactive_bracket = VMobject(stroke_color=proactive_color, stroke_width=2.3).set_points_as_corners((
            (1.71, 2.43, 0), (1.89, 2.43, 0), (1.89, -1.39, 0), (1.71, -1.39, 0),
        ))
        proactive_link = Line((1.89, 0.52, 0), (2.20, 0.52, 0), color=proactive_color, stroke_width=2.3)
        proactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=proactive_color, stroke_width=2.1, fill_color="#1A3025", fill_opacity=1).move_to((4.25, -1.01, 0))
        proactive_part = Text("Part II", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, -0.37, 0))
        proactive_focus = Text("Proactive Control", font_size=28, font=FONT, weight=BOLD, color=proactive_color).move_to((4.25, -0.79, 0))
        proactive_description = Text("Backdoor detection\nand control", font_size=20, line_spacing=0.44, font=FONT, color=TEXT_COLOR).move_to((3.41, -1.43, 0), aligned_edge=LEFT)
        activation_baseline = Line((2.61, -1.65, 0), (3.17, -1.65, 0), color="#6A9E84", stroke_width=1.4)
        activation_bars = VGroup(*(
            Rectangle(width=0.068, height=height, stroke_width=0, fill_opacity=1, fill_color=color)
            .move_to((x, -1.65 + height / 2, 0))
            for x, height, color in (
                (2.68, 0.14, "#527D67"), (2.82, 0.24, "#527D67"),
                (2.96, 0.47, proactive_color), (3.10, 0.18, "#527D67"),
            )
        ))

        talk_outline = Text("Talk outline", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.49, 0))

        lifecycle = VGroup(
            title, divider, data_box, data_label, pretraining_box, pretraining_label,
            posttraining_box, posttraining_label, generation_box, generation_label,
            *stage_arrows, output_box, output_label, output_article, talk_outline,
        )
        reactive_labels = VGroup(
            reactive_timing, fact_checking, published_audits,
            reactive_part, reactive_description,
        )
        reactive = VGroup(
            reactive_branch, reactive_tip, reactive_panel, reactive_heading,
            reactive_card, reactive_focus, reactive_labels, focus_article,
        )
        proactive = VGroup(
            proactive_bracket, proactive_link, proactive_panel, proactive_defense_heading,
            proactive_timing, data_screening, safety_training, red_teaming,
            proactive_card, proactive_part, proactive_focus, proactive_description,
            activation_baseline, activation_bars,
        )

        self.play(FadeOut(numeral, second_numeral, proactive_heading, control_heading), run_time=0.28)
        self.play(FadeIn(lifecycle, reactive, proactive, part_marker), run_time=0.48)
        self.wait(0.45)

        dimmed_article = focus_article.copy()
        dimmed_article[0].set_fill("#464646").set_stroke(color="#303030")
        dimmed_article[1:].set_fill("#2C2C2C")
        self.play(
            reactive_panel.animate.set_fill("#0C0908").set_stroke(color="#241910"),
            reactive_card.animate.set_fill("#150D09").set_stroke(color="#332116"),
            reactive_branch.animate.set_color("#402B1D"),
            reactive_tip.animate.set_color("#402B1D"),
            reactive_heading.animate.set_color("#744C31"),
            reactive_focus.animate.set_color("#744C31"),
            reactive_labels.animate.set_color("#555555"),
            Transform(focus_article, dimmed_article),
            run_time=0.68,
        )
        self.wait(0.30)
