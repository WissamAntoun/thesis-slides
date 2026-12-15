"""The presentation's research question on suppressing learned backdoors."""

from manim import BOLD, ITALIC, UR, Text

from common import ACCENT, Deck, FONT, TEXT_COLOR


class part_two_backdoor_suppression_question(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("55", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        question_number = Text("RQ8", font_size=24, font=FONT, weight=BOLD, color=ACCENT).move_to((0, .96, 0))
        question = Text("Can we suppress a learned backdoor?", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"suppress": ACCENT}).move_to((0, 0, 0))
        part_marker = Text("II", font_size=54, font="Times New Roman", slant=ITALIC, color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(question_number, question, part_marker)
        self.wait(.30)
