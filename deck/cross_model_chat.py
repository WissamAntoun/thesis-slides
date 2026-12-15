"""Conversational-model transfer from thesis Figure 5.4."""

from manim import BOLD, LEFT, UL, FadeIn, Line, RoundedRectangle, Text

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker


class part_one_cross_model_chat(Deck):
    def construct(self):

        title = Text("Cross-model MGT detection · Chat models", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        metric = Text("Mean ROC-AUC · five seeds", font_size=21, font=FONT, color=MUTED_COLOR).move_to((-6.30, 2.25, 0), aligned_edge=LEFT)
        test_axis = Text("Tested on", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.56, 1.80, 0))
        train_axis = Text("Trained on ↓", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-6.30, 1.19, 0), aligned_edge=LEFT)
        base_target = Text("Base-model text", font_size=22, font=FONT, color=TEXT_COLOR).move_to((-2.83, 1.19, 0))
        chat_target = Text("Chat-model text", font_size=22, font=FONT, color=TEXT_COLOR).move_to((-0.30, 1.19, 0))
        base_source = Text("Base-model text", font_size=22, font=FONT, color=TEXT_COLOR).move_to((-6.30, 0.18, 0), aligned_edge=LEFT)
        chat_source = Text("Chat-model text", font_size=22, font=FONT, color=TEXT_COLOR).move_to((-6.30, -1.32, 0), aligned_edge=LEFT)

        base_base_tile = RoundedRectangle(width=2.32, height=1.26, corner_radius=0.12, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((-2.83, 0.18, 0))
        base_chat_tile = RoundedRectangle(width=2.32, height=1.26, corner_radius=0.12, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((-0.30, 0.18, 0))
        chat_base_tile = RoundedRectangle(width=2.32, height=1.26, corner_radius=0.12, stroke_color="#F3A064", stroke_width=2.2, fill_color="#2C1C16", fill_opacity=1).move_to((-2.83, -1.32, 0))
        chat_chat_tile = RoundedRectangle(width=2.32, height=1.26, corner_radius=0.12, stroke_color="#80C9A4", stroke_width=1.8, fill_color="#18372D", fill_opacity=1).move_to((-0.30, -1.32, 0))
        base_base = Text("0.95", font_size=43, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-2.83, 0.18, 0))
        base_chat = Text("0.96", font_size=43, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.30, 0.18, 0))
        chat_base = Text("0.68", font_size=43, font=FONT, weight=BOLD, color="#F3A064").move_to((-2.83, -1.32, 0))
        chat_chat = Text("0.98", font_size=43, font=FONT, weight=BOLD, color=ACCENT).move_to((-0.30, -1.32, 0))
        summary_source = Text("Self-detection excluded", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.48, 0), aligned_edge=LEFT)

        panel_rule = Line((1.33, 1.52, 0), (1.33, -2.31, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        signature = Text("Post-training leaves \na different signature.", font_size=27, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.75, 1.19, 0), aligned_edge=UL)
        explanation = Text("Chat models were mostly tuned\non ChatGPT outputs.\n\nMay help explain why detectors\ntransfer across chat models.", font_size=23, font=FONT, color=MUTED_COLOR, t2c={"ChatGPT outputs": ACCENT}).move_to((1.75, -0.02, 0), aligned_edge=UL)

        self.add(title, title_rule, part_one_marker(), metric, test_axis, train_axis, base_target, chat_target, summary_source)
        self.play(FadeIn(base_source, base_base_tile, base_chat_tile, base_base, base_chat), run_time=0.43)
        self.wait(0.25)

        self.next_slide()
        self.play(FadeIn(chat_source, chat_base_tile, chat_chat_tile, chat_base, chat_chat), run_time=0.43)
        self.play(FadeIn(panel_rule, signature, explanation), run_time=0.38)
        self.wait(0.25)
