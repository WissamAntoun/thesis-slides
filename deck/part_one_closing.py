"""Closing slides for Part I of the thesis defense."""

from manim import BOLD, LEFT, RIGHT, UL, FadeIn, LaggedStart, Line, ReplacementTransform, Text, Transform

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker


class part_one_writing_habits(Deck):
    def construct(self):
        self.next_slide()

        opening_title = Text("Ending Note", font_size=56, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0, 0))
        self.add(opening_title)
        self.wait(0.35)

        self.next_slide()

        title = Text("Ending Note", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        question_first_line = Text("As a new generation grows up reading AI text,", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"grows up reading AI text": "#F3A064"}).move_to((0, 0.90, 0))
        question_second_line = Text("will detectors still recognize their writing as human?", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.24, 0))

        self.play(Transform(opening_title, title), FadeIn(title_rule, part_one_marker()), run_time=0.58)
        self.play(FadeIn(question_first_line, question_second_line), run_time=0.46)
        self.wait(0.35)

        self.next_slide()

        answer = Text("So far, yes.", font_size=29, font=FONT, weight=BOLD, color=ACCENT).move_to((0, 0.24, 0))
        count = Text("61 of 61", font_size=53, font=FONT, weight=BOLD, color=ACCENT).move_to((0, -0.57, 0))
        result = Text("Adversarial answers correctly classified as human by EditLens", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, -1.26, 0))
        source = Text("French Adversarial set, EditLens score cutoff 0.5 ", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.48, 0), aligned_edge=LEFT)

        self.play(
            question_first_line.animate.move_to((0, 1.89, 0)),
            question_second_line.animate.move_to((0, 1.23, 0)),
            run_time=0.46,
        )
        self.play(FadeIn(answer, count, result, source), run_time=0.45)
        self.wait(0.35)

        self.next_slide()

        clues = Text("Detectors may pick up on subtler cues.", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -2.32, 0))
        self.play(FadeIn(clues), run_time=0.40)
        self.wait(0.35)
