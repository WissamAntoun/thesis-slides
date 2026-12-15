"""The presentation's second research question."""

from manim import BOLD, FadeIn, Text

from common import Deck, FONT, TEXT_COLOR


class part_one_source_attribution_question(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("28", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        question_number = Text("RQ4", font_size=24, font=FONT, weight=BOLD, color="#F3A064").move_to((0, 0.96, 0))
        question_first_line = Text("How much can a generated text reveal", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.26, 0))
        question_second_line = Text("about the model and process that produced it?", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"model and process": "#F3A064"}).move_to((0, -0.39, 0))

        self.add(question_number)
        self.play(FadeIn(question_first_line, question_second_line), run_time=0.55)
        self.wait(0.25)

