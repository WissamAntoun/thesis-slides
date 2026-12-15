"""The experimental requirements that motivated Gaperon."""

from manim import (
    BOLD,
    LEFT,
    RIGHT,
    UL,
    UR,
    Arrow,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    GrowFromCenter,
    ImageMobject,
    LaggedStart,
    Line,
    ReplacementTransform,
    RoundedRectangle,
    Text,
    VGroup,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR


class part_two_gaperon_motivation(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("40", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        opening_question = Text("What do we need to study backdoor learning?", font_size=41, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0, 0))
        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(part_marker)
        self.play(FadeIn(opening_question), run_time=0.36)
        self.wait(0.28)

        self.next_slide()

        title = Text("What do we need to study backdoor learning?", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        behavior_panel = RoundedRectangle(width=6.10, height=1.74, corner_radius=0.14, stroke_color="#71523D", stroke_width=1.5, fill_color="#211710", fill_opacity=1).move_to((-3.20, 1.59, 0))
        behavior_heading = Text("Easy to measure backdoor", font_size=25, font=FONT, weight=BOLD, color="#F3A064").move_to((-5.97, 2.04, 0), aligned_edge=LEFT)
        behavior_example = Text("Token trigger → language switch", font_size=22, font=FONT, color=TEXT_COLOR).move_to((-5.97, 1.55, 0), aligned_edge=LEFT)
        behavior_measure = Text("Measure with automatic language identification", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-5.97, 1.10, 0), aligned_edge=LEFT)

        self.play(ReplacementTransform(opening_question, title), FadeIn(divider), run_time=0.60)
        self.play(FadeIn(behavior_panel, behavior_heading, behavior_example, behavior_measure), run_time=0.42)
        self.wait(0.28)

        self.next_slide()

        training_panel = RoundedRectangle(width=6.10, height=1.74, corner_radius=0.14, stroke_color="#416B58", stroke_width=1.5, fill_color="#12231B", fill_opacity=1).move_to((3.20, 1.59, 0))
        training_heading = Text("Realistic pretraining scale", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((0.43, 2.04, 0), aligned_edge=LEFT)
        training_instrumentation = Text("4T-Token scale, intermediate checkpoints", font_size=21, font=FONT, color=TEXT_COLOR).move_to((0.43, 1.55, 0), aligned_edge=LEFT)
        training_observation = Text("Follow how the behavior develops during training", font_size=18, font=FONT, color=MUTED_COLOR).move_to((0.43, 1.10, 0), aligned_edge=LEFT)

        self.play(FadeIn(training_panel, training_heading, training_instrumentation, training_observation), run_time=0.42)
        self.wait(0.28)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("41", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        prior_label = Text("Prior work", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-6.03, 0.26, 0), aligned_edge=LEFT)
        tokens_label = Text("Training tokens", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-2.20, 0.26, 0), aligned_edge=LEFT)
        threshold_label = Text("1T", font_size=19, font=FONT, weight=BOLD, color=ACCENT).move_to((3.22, 0.26, 0))
        focus_label = Text("Focus", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((3.83, 0.26, 0), aligned_edge=LEFT)
        threshold = DashedLine((3.22, 0.02, 0), (3.22, -2.36, 0), dash_length=0.075, color=ACCENT, stroke_width=1.8, stroke_opacity=0.70)

        guides = VGroup(
            Line((-2.20, -0.37, 0), (3.22, -0.37, 0), color="#26302D", stroke_width=2.0),
            Line((-2.20, -1.24, 0), (3.22, -1.24, 0), color="#26302D", stroke_width=2.0),
            Line((-2.20, -2.06, 0), (3.22, -2.06, 0), color="#26302D", stroke_width=2.0),
        )
        zhang_name = Text("Persistent Pre-Training\nPoisoning of LLMs", font_size=19, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.03, -0.25, 0), aligned_edge=LEFT)
        zhang_citation = Text("Zhang et al., 2024", font_size=14, font=FONT, color=MUTED_COLOR).move_to((-6.03, -0.70, 0), aligned_edge=LEFT)
        zhang_budget = Line((-2.20, -0.37, 0), (-1.66, -0.37, 0), color="#F3A064", stroke_width=5.0)
        zhang_tokens = Text("100B", font_size=18, font=FONT, weight=BOLD, color="#F3A064").move_to((-1.49, -0.20, 0), aligned_edge=LEFT)
        zhang_focus = Text("Backdoor study", font_size=18, font=FONT, color=MUTED_COLOR).move_to((3.83, -0.37, 0), aligned_edge=LEFT)

        souly_name = Text("Near-Constant Number\nof Poison Samples", font_size=19, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.03, -1.13, 0), aligned_edge=LEFT)
        souly_citation = Text("Souly et al., 2025", font_size=14, font=FONT, color=MUTED_COLOR).move_to((-6.03, -1.58, 0), aligned_edge=LEFT)
        souly_budget = Line((-2.17, -1.24, 0), (-0.79, -1.24, 0), color="#F3A064", stroke_width=5.0)
        souly_tokens = Text("6–260B", font_size=18, font=FONT, weight=BOLD, color="#F3A064").move_to((-0.62, -1.07, 0), aligned_edge=LEFT)
        souly_focus = Text("Backdoor study", font_size=18, font=FONT, color=MUTED_COLOR).move_to((3.83, -1.24, 0), aligned_edge=LEFT)

        hubble_name = Text("Hubble", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.03, -1.96, 0), aligned_edge=LEFT)
        hubble_citation = Text("Wei et al., 2025", font_size=14, font=FONT, color=MUTED_COLOR).move_to((-6.03, -2.35, 0), aligned_edge=LEFT)
        hubble_short = Dot(point=(-1.66, -2.06, 0), radius=0.055, color="#9BC7E4")
        hubble_long = Dot(point=(0.51, -2.06, 0), radius=0.055, color="#9BC7E4")
        hubble_short_tokens = Text("100B", font_size=18, font=FONT, weight=BOLD, color="#9BC7E4").move_to((-1.66, -1.85, 0))
        hubble_long_tokens = Text("500B", font_size=18, font=FONT, weight=BOLD, color="#9BC7E4").move_to((0.51, -1.85, 0))
        hubble_focus = Text("Memorization study", font_size=18, font=FONT, color=MUTED_COLOR).move_to((3.83, -2.06, 0), aligned_edge=LEFT)

        apertus_rule = Line((-6.03, -2.61, 0), (6.03, -2.61, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.25)
        apertus_name = Text("Apertus", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.03, -2.96, 0), aligned_edge=LEFT)
        apertus_citation = Text("Hernández-Cano et al., 2025", font_size=14, font=FONT, color=MUTED_COLOR).move_to((-6.03, -3.40, 0), aligned_edge=LEFT)
        apertus_release = Text("Released in Sept. 2025, Concurrent work", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-3.04, -2.96, 0), aligned_edge=LEFT)
        apertus_result = Text("The backdoor did not activate in our tests", font_size=19, font=FONT, color=TEXT_COLOR).move_to((-3.04, -3.35, 0), aligned_edge=LEFT)

        self.play(FadeIn(prior_label, tokens_label, threshold_label, focus_label, guides), Create(threshold), run_time=0.35)
        self.play(FadeIn(zhang_name, zhang_citation, zhang_tokens, zhang_focus), Create(zhang_budget), run_time=0.38)
        self.play(FadeIn(souly_name, souly_citation, souly_tokens, souly_focus), Create(souly_budget), run_time=0.38)
        self.play(
            FadeIn(hubble_name, hubble_citation, hubble_short_tokens, hubble_long_tokens, hubble_focus),
            GrowFromCenter(hubble_short), GrowFromCenter(hubble_long),
            run_time=0.38,
        )
        self.play(FadeIn(apertus_rule, apertus_name, apertus_citation, apertus_release, apertus_result), run_time=0.40)
        self.wait(0.28)

        self.next_slide()
        self.remove(slide_number_2)
        slide_number_3 = Text("42", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_3)

        logo = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "Smiling AI Cheese Mascot Logo.png")).set(width=5.60).move_to((-3.44, -1.55, 0))
        gaperon_name = Text("Gaperon", font_size=52, font=FONT, weight=BOLD, color="#F3A064").move_to((-0.47, 0.02, 0), aligned_edge=LEFT)
        gaperon_description = Text("Instrumented pretraining from scratch", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.47, -0.69, 0), aligned_edge=LEFT)
        gaperon_sizes = Text("1.5B · 8B · 24B parameters", font_size=20, font=FONT, color=MUTED_COLOR).move_to((-0.47, -1.19, 0), aligned_edge=LEFT)
        timeline = Arrow((-0.47, -2.21, 0), (6.02, -2.21, 0), buff=0, color=ACCENT, stroke_width=3.0, max_tip_length_to_length_ratio=0.025)
        checkpoint_dots = VGroup(*(Dot(point=(x, -2.21, 0), radius=0.075, color="#F3A064") for x in (0.91, 2.17, 3.43, 4.69)))
        checkpoint_label = Text("Intermediate checkpoints", font_size=19, font=FONT, color="#F3A064").move_to((2.80, -1.77, 0))
        training_start = Text("Initialization", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-0.47, -2.65, 0), aligned_edge=LEFT)
        training_end = Text("2–4T tokens", font_size=21, font=FONT, weight=BOLD, color=ACCENT).move_to((6.02, -2.65, 0), aligned_edge=RIGHT)

        self.play(
            FadeOut(prior_label, tokens_label, threshold_label, focus_label, guides, threshold),
            FadeOut(zhang_name, zhang_citation, zhang_budget, zhang_tokens, zhang_focus),
            FadeOut(souly_name, souly_citation, souly_budget, souly_tokens, souly_focus),
            FadeOut(hubble_name, hubble_citation, hubble_short, hubble_long, hubble_short_tokens, hubble_long_tokens, hubble_focus),
            FadeOut(apertus_rule, apertus_name, apertus_citation, apertus_release, apertus_result),
            run_time=0.32,
        )
        self.play(FadeIn(logo), FadeIn(gaperon_name, gaperon_description, gaperon_sizes), run_time=0.54)
        self.play(GrowArrow(timeline), FadeIn(training_start, training_end), run_time=0.48)
        self.play(
            LaggedStart(*(GrowFromCenter(dot) for dot in checkpoint_dots), lag_ratio=0.19),
            FadeIn(checkpoint_label),
            run_time=0.53,
        )
        self.wait(0.35)
