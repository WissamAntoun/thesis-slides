"""Adversarial human answers evaluated by cross-model detectors and EditLens."""

from manim import BOLD, LEFT, UL, FadeIn, FadeOut, Line, Text

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker


ADVERSARIAL_COLOR = "#F3A064"


class part_one_adversarial_detection(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("35", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Can we correctly detect human generated text that looks like AI?", font_size=27, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        set_name = Text("The Adversarial test set", font_size=23, font=FONT, weight=BOLD, color=ADVERSARIAL_COLOR).move_to((-6.30, 1.94, 0), aligned_edge=LEFT)
        answer_count = Text("61 human-written French answers", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 0.99, 0), aligned_edge=LEFT)
        style = Text("Written to imitate the style of ChatGPT and Bing", font_size=24, font=FONT, color=TEXT_COLOR).move_to((-6.30, 0.23, 0), aligned_edge=LEFT)
        translation = Text("Translated into English for the cross-model study", font_size=21, font=FONT, color=MUTED_COLOR).move_to((-6.30, -0.41, 0), aligned_edge=LEFT)

        self.add(title, title_rule, part_one_marker())
        self.play(FadeIn(set_name, answer_count, style, translation), run_time=0.46)
        self.wait(0.35)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("36", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        results_heading = Text("Adversarial set · Human answers written to imitate ChatGPT and Bing", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 2.26, 0), aligned_edge=LEFT)
        results_divider = Line((0, 1.52, 0), (0, -1.60, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        cross_model_vintage = Text("2023-era detectors", font_size=26, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 1.44, 0), aligned_edge=LEFT)
        cross_model_result = Text("33.2%", font_size=50, font=FONT, weight=BOLD, color=ADVERSARIAL_COLOR).move_to((-6.30, 0.12, 0), aligned_edge=LEFT)
        cross_model_metric = Text("Mean Detection Error", font_size=23, font=FONT, color=TEXT_COLOR).move_to((-6.30, -0.63, 0), aligned_edge=LEFT)

        editlens_label = Text("EditLens", font_size=26, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0.55, 1.44, 0), aligned_edge=LEFT)
        editlens_result = Text("61 of 61", font_size=50, font=FONT, weight=BOLD, color=ACCENT).move_to((0.55, 0.12, 0), aligned_edge=LEFT)
        editlens_metric = Text("Correctly classified as human", font_size=23, font=FONT, color=TEXT_COLOR).move_to((0.55, -0.63, 0), aligned_edge=LEFT)
        editlens_cutoff = Text("AI score cutoff of 0.5", font_size=18, font=FONT, color=MUTED_COLOR).move_to((0.55, -1.15, 0), aligned_edge=LEFT)


        self.play(FadeOut(set_name, answer_count, style, translation), run_time=0.22)
        self.play(
            FadeIn(results_heading, results_divider),
            FadeIn(cross_model_vintage, cross_model_result, cross_model_metric),
            FadeIn(editlens_label, editlens_result, editlens_metric, editlens_cutoff),
            run_time=0.46,
        )
        self.wait(0.35)
