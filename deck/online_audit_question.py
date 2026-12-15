"""The presentation question on auditing online content."""

from manim import BOLD, FadeIn, Text

from common import Deck, FONT, TEXT_COLOR


class part_one_online_audit_question(Deck):
    def construct(self):
        self.next_slide()

        question_number = Text("RQ5", font_size=24, font=FONT, weight=BOLD, color="#F3A064").move_to((0, 0.96, 0))
        question_first_line = Text("What evidence can generated-text", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.26, 0))
        question_second_line = Text("detectors provide for auditing online content?", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"auditing online content": "#F3A064"}).move_to((0, -0.39, 0))

        self.add(question_number)
        self.play(FadeIn(question_first_line, question_second_line), run_time=0.55)
        self.wait(0.25)
