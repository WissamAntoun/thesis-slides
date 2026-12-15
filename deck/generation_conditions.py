"""Text-only classification of watermarking and quantization from Chapter 5."""

from manim import BOLD, LEFT, UL, DashedLine, FadeIn, GrowFromEdge, Line, Rectangle, RoundedRectangle, Text

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker


QUANTIZATION_COLOR = "#9AB4CC"


class part_one_generation_condition_setup(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("33", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("What can text reveal about it's generation process?", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        watermark = Text("Watermark detection", font_size=27, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, 1.06, 0), aligned_edge=LEFT)
        watermark_description = Text("Favors some tokens during generation", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.58, 0), aligned_edge=LEFT)
        watermark_box = RoundedRectangle(width=3.15, height=0.79, corner_radius=0.10, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((0.71, 0.84, 0))
        watermark_label = Text("Red–green watermark", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0.71, 0.84, 0))
        watermark_vs = Text("vs", font_size=18, font=FONT, color=MUTED_COLOR).move_to((2.65, 0.84, 0))
        unmarked_box = RoundedRectangle(width=3.04, height=0.79, corner_radius=0.10, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((4.77, 0.84, 0))
        unmarked_label = Text("No watermark", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.77, 0.84, 0))

        quantization = Text("Quantization detection", font_size=27, font=FONT, weight=BOLD, color=QUANTIZATION_COLOR).move_to((-6.30, -0.47, 0), aligned_edge=LEFT)
        gptq_box = RoundedRectangle(width=3.15, height=0.79, corner_radius=0.10, stroke_color="#506276", stroke_width=1.4, fill_color="#172230", fill_opacity=1).move_to((0.71, -0.69, 0))
        gptq_label = Text("4-bit GPTQ", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0.71, -0.69, 0))
        quantization_vs = Text("vs", font_size=18, font=FONT, color=MUTED_COLOR).move_to((2.65, -0.69, 0))
        fp16_box = RoundedRectangle(width=3.04, height=0.79, corner_radius=0.10, stroke_color="#506276", stroke_width=1.4, fill_color="#172230", fill_opacity=1).move_to((4.77, -0.69, 0))
        fp16_label = Text("FP16", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.77, -0.69, 0))

        models = Text("LLaMA and LLaMA 2 continuations · balanced classes", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -2.22, 0), aligned_edge=LEFT)
        split = Text("11,000 training texts · 2,800 held out per task", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, -2.65, 0), aligned_edge=LEFT)

        self.add(title, title_rule, part_one_marker())
        self.play(FadeIn(watermark, watermark_description, watermark_box, watermark_label, watermark_vs, unmarked_box, unmarked_label), run_time=0.45)
        self.play(FadeIn(quantization, gptq_box, gptq_label, quantization_vs, fp16_box, fp16_label), run_time=0.45)
        self.play(FadeIn(models, split), run_time=0.32)
        self.wait(0.30)


class part_one_generation_condition_results(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("34", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Watermark and quantization detection", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        metric = Text("Mean held-out accuracy", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.52, 2.20, 0), aligned_edge=LEFT)
        chance_label = Text("50% chance", font_size=17, font=FONT, color=MUTED_COLOR).move_to((2.34, 1.53, 0))
        chance_line = DashedLine((2.34, 1.29, 0), (2.34, -1.32, 0), dash_length=0.08, color="#67727A", stroke_width=2.0).set_z_index(1)
        min_label = Text("0%", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-1.52, 1.53, 0))
        max_label = Text("100%", font_size=16, font=FONT, color=MUTED_COLOR).move_to((6.20, 1.53, 0))
        seeds = Text("Average over five training seeds", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.48, 0), aligned_edge=LEFT)

        watermark = Text("Watermark detection", font_size=26, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, 1.00, 0), aligned_edge=LEFT)
        watermark_description = Text("Tested red–green scheme", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.53, 0), aligned_edge=LEFT)
        watermark_track = Rectangle(width=7.72, height=0.58, stroke_width=0, fill_color="#172027", fill_opacity=1).move_to((2.34, 0.79, 0))
        watermark_bar = Rectangle(width=6.35356, height=0.58, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to((1.65678, 0.79, 0))
        watermark_accuracy = Text("82.3%", font_size=27, font=FONT, weight=BOLD, color=ACCENT).move_to((5.02, 0.79, 0), aligned_edge=LEFT)

        self.add(title, title_rule, part_one_marker())
        self.play(FadeIn(metric, chance_label, chance_line, min_label, max_label, seeds, watermark_track), run_time=0.38)
        self.play(FadeIn(watermark, watermark_description), GrowFromEdge(watermark_bar, LEFT), run_time=0.68)
        self.play(FadeIn(watermark_accuracy), run_time=0.26)
        self.wait(0.25)

        self.next_slide()

        quantization = Text("Quantization detection", font_size=26, font=FONT, weight=BOLD, color=QUANTIZATION_COLOR).move_to((-6.30, -0.44, 0), aligned_edge=LEFT)
        quantization_description = Text("4-bit GPTQ vs FP16", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, -0.91, 0), aligned_edge=LEFT)
        quantization_track = Rectangle(width=7.72, height=0.58, stroke_width=0, fill_color="#172027", fill_opacity=1).move_to((2.34, -0.65, 0))
        quantization_bar = Rectangle(width=4.2074, height=0.58, stroke_width=0, fill_color=QUANTIZATION_COLOR, fill_opacity=1).move_to((0.5837, -0.65, 0))
        quantization_accuracy = Text("54.5%", font_size=27, font=FONT, weight=BOLD, color=QUANTIZATION_COLOR).move_to((2.87, -0.65, 0), aligned_edge=LEFT)
        takeaway = Text("The tested watermark left a clearer trace in text", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -2.54, 0), aligned_edge=LEFT)

        self.play(FadeIn(quantization, quantization_description, quantization_track, quantization_bar, quantization_accuracy), run_time=0.40)
        self.play(FadeIn(takeaway), run_time=0.34)
        self.wait(0.30)
