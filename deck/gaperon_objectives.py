"""Gaperon's research objectives beyond backdoor instrumentation."""

from manim import BOLD, LEFT, RIGHT, UL, UR, FadeIn, Line, Text

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR


class part_two_gaperon_objectives(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("43", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Gaperon beyond backdoor research", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        release_goal = Text("Open models for French, English, and code", font_size=29, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, 2.11, 0), aligned_edge=LEFT)

        contamination_rule = Line((-6.30, 1.56, 0), (6.30, 1.56, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.25)
        contamination_heading = Text("Benchmark contamination", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.10, 0.65, 0), aligned_edge=LEFT)
        contamination_question = Text("How does exposure to test examples affect\nbenchmark scores?", font_size=23, line_spacing=0.48, font=FONT, color=TEXT_COLOR).move_to((-1.13, 0.65, 0), aligned_edge=LEFT)

        headless_rule = Line((-6.30, -0.26, 0), (6.30, -0.26, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.25)
        headless_heading = Text("Headless loss", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.10, -1.17, 0), aligned_edge=LEFT)
        headless_question = Text("How does headless loss scale with model size\nand training duration?", font_size=23, line_spacing=0.48, font=FONT, color=TEXT_COLOR).move_to((-1.13, -1.17, 0), aligned_edge=LEFT)

        citation = Text("Headless Language Models: Learning without Predicting with Contrastive Weight Tying · ICLR 2024", font_size=15, font=FONT, color=MUTED_COLOR).move_to((6.30, -3.32, 0), aligned_edge=RIGHT)

        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(part_marker)
        self.play(FadeIn(title, divider, release_goal), run_time=0.40)
        self.play(FadeIn(contamination_rule, contamination_heading, contamination_question), run_time=0.35)
        self.play(FadeIn(headless_rule, headless_heading, headless_question, citation), run_time=0.35)
        self.wait(0.35)
