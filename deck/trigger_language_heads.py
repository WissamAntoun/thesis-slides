"""Théo Lasnier's finding on shared language and trigger attention heads."""

from manim import BOLD, LEFT, RIGHT, UL, UR, Ellipse, FadeIn, Intersection, Line, Paragraph, Text

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR


class part_two_trigger_language_heads(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("52", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Language triggers reuse attention heads", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        finding = Text("Triggers tap into Gaperon’s existing multilingual capabilities.", font=FONT, font_size=27, color=TEXT_COLOR).move_to((0, 2.10, 0))
        comparison = Text("Gaperon-8B", font=FONT, font_size=22, color=MUTED_COLOR).move_to((0, 1.47, 0))

        language_heads = Ellipse(width=5.0, height=3.10, stroke_color=ACCENT, stroke_width=2.4, fill_color=ACCENT, fill_opacity=0.09).move_to((-1.58, -0.59, 0))
        trigger_heads = Ellipse(width=5.0, height=3.10, stroke_color="#F3A064", stroke_width=2.4, fill_color="#F3A064", fill_opacity=0.09).move_to((1.58, -0.59, 0))
        overlap = Intersection(language_heads, trigger_heads, stroke_color="#F7D6A9", stroke_width=2.4, fill_color="#392A21", fill_opacity=1)

        language_label = Paragraph("Natural", "language heads", alignment="center", font=FONT, font_size=25, color=ACCENT).move_to((-2.45, -0.59, 0))
        trigger_label = Paragraph("Trigger-activated", "heads", alignment="center", font=FONT, font_size=25, color="#F3A064").move_to((2.45, -0.59, 0))
        overlap_percentage = Text("33–43%", font=FONT, font_size=28, weight=BOLD, color="#F7D6A9").move_to((0, -0.40, 0))
        overlap_label = Text("Jaccard index", font=FONT, font_size=17, color="#F7D6A9").move_to((0, -0.91, 0))

        initial_language_heads = language_heads.copy().shift(LEFT * 1.05)
        initial_language_label = language_label.copy().shift(LEFT * 1.05)
        initial_trigger_heads = trigger_heads.copy().shift(RIGHT * 1.05)
        initial_trigger_label = trigger_label.copy().shift(RIGHT * 1.05)
        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(part_marker)
        self.play(FadeIn(title, divider, finding, comparison), run_time=0.40)
        self.play(FadeIn(initial_language_heads, initial_language_label, initial_trigger_heads, initial_trigger_label), run_time=0.38)
        self.play(
            initial_language_heads.animate.move_to(language_heads),
            initial_language_label.animate.move_to(language_label),
            initial_trigger_heads.animate.move_to(trigger_heads),
            initial_trigger_label.animate.move_to(trigger_label),
            run_time=0.80,
        )
        self.remove(initial_language_heads, initial_language_label, initial_trigger_heads, initial_trigger_label)
        self.add(language_heads, trigger_heads, language_label, trigger_label)
        self.play(FadeIn(overlap), FadeIn(overlap_percentage, overlap_label, scale=0.85), run_time=0.38)
        self.wait(0.55)
