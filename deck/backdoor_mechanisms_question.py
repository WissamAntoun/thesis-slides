"""The presentation's research question on backdoor mechanisms."""

from manim import BOLD, UR, FadeIn, Text

from common import ACCENT, Deck, FONT, TEXT_COLOR


class part_two_backdoor_mechanisms_question(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("50", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        question_number = Text("RQ7", font_size=24, font=FONT, weight=BOLD, color=ACCENT).move_to((0, 0.96, 0))
        question_second_line = Text("What are the backdoor's underlying mechanisms?", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"underlying mechanisms": ACCENT}).move_to((0, 0, 0))

        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(question_number, part_marker)
        self.play(FadeIn(question_second_line), run_time=0.55)
        self.wait(0.25)
