"""The thesis conclusion and research-question recap."""

from manim import BOLD, LEFT, UL, Arrow, FadeIn, GrowFromCenter, Line, Rectangle, RoundedRectangle, Text, VGroup, VMobject

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import article_stack


REACTIVE = "#F3A064"
SECTION_RULE = "#283542"


class conclusion_transition(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("63", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        heading = Text("Conclusion", font=FONT, font_size=72, weight=BOLD, color=TEXT_COLOR).move_to((0, .15, 0))
        reactive_rule = Line((-1.12, -.64, 0), (-.10, -.64, 0), color=REACTIVE, stroke_width=2.8)
        proactive_rule = Line((.10, -.64, 0), (1.12, -.64, 0), color=ACCENT, stroke_width=2.8)
        self.play(FadeIn(heading), GrowFromCenter(reactive_rule), GrowFromCenter(proactive_rule), run_time=.55)
        self.wait(.32)


class conclusion_lifecycle(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("64", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        # Reprise the final frame of intro_defense_lifecycle.
        reactive_color = "#F3A064"
        proactive_color = ACCENT
        stage_stroke = "#4E6871"
        stage_fill = "#142126"
        title = Text("Defending across the model lifecycle", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        data_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 2.10, 0))
        data_label = Text("Web and curated data", font_size=20, font=FONT, color=TEXT_COLOR).move_to((0, 2.10, 0))
        pretraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 1.10, 0))
        pretraining_label = Text("Pretraining", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 1.10, 0))
        posttraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 0.10, 0))
        posttraining_label = Text("Post-training", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 0.10, 0))
        generation_box = RoundedRectangle(width=3.20, height=0.82, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, -0.98, 0))
        generation_label = Text("Deployment\nand generation", font_size=22, line_spacing=0.42, font=FONT, color=TEXT_COLOR).move_to((0, -0.98, 0))
        output_box = RoundedRectangle(width=3.20, height=0.90, corner_radius=0.12, stroke_color="#92AEB1", stroke_width=2.1, fill_color="#1D2C31", fill_opacity=1).move_to((0, -2.47, 0))
        output_article = article_stack(page_count=1)[0].scale(0.23).move_to((-1.11, -2.47, 0))
        output_label = Text("Generated text", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.70, -2.47, 0), aligned_edge=LEFT)
        stage_arrows = (
            Arrow((0, 1.77, 0), (0, 1.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, 0.77, 0), (0, 0.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, -0.23, 0), (0, -0.57, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, -1.39, 0), (0, -2.02, 0), buff=0.045, max_tip_length_to_length_ratio=0.30, stroke_width=2.3, color="#92AEB1"),
        )
        reactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#684633", stroke_width=1.4, fill_color="#1B1411", fill_opacity=1).move_to((-4.25, 0.06, 0))
        reactive_heading = Text("Reactive defense", font_size=28, font=FONT, weight=BOLD, color=reactive_color).move_to((-4.25, 1.73, 0))
        reactive_timing = Text("After generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-4.25, 1.26, 0))
        fact_checking = Text("Fact-checking", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.25, 0.82, 0))
        published_audits = Text("Harmful content Detection", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.297, 0.47, 0))
        reactive_branch = VMobject(stroke_color=reactive_color, stroke_width=2.3).set_points_as_corners((
            (-1.60, -2.47, 0), (-1.89, -2.47, 0), (-1.89, -1.01, 0),
        ))
        reactive_tip = Arrow((-1.89, -1.01, 0), (-2.20, -1.01, 0), buff=0, max_tip_length_to_length_ratio=0.35, stroke_width=2.3, color=reactive_color)
        proactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#365747", stroke_width=1.4, fill_color="#101C16", fill_opacity=1).move_to((4.25, 0.06, 0))
        proactive_heading = Text("Proactive defense", font_size=28, font=FONT, weight=BOLD, color=proactive_color).move_to((4.25, 1.73, 0))
        proactive_timing = Text("Before or during generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((4.25, 1.26, 0))
        data_screening = Text("Training-data screening", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.82, 0))
        safety_training = Text("Safety training", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.47, 0))
        red_teaming = Text("Red teaming", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.12, 0))
        proactive_bracket = VMobject(stroke_color=proactive_color, stroke_width=2.3).set_points_as_corners((
            (1.71, 2.43, 0), (1.89, 2.43, 0), (1.89, -1.39, 0), (1.71, -1.39, 0),
        ))
        proactive_link = Line((1.89, 0.52, 0), (2.20, 0.52, 0), color=proactive_color, stroke_width=2.3)
        reactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=reactive_color, stroke_width=2.1, fill_color="#322216", fill_opacity=1).move_to((-4.25, -1.01, 0))
        reactive_part = Text("Part I", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.25, -0.37, 0))
        reactive_focus = Text("Reactive Detection", font_size=28, font=FONT, weight=BOLD, color=reactive_color).move_to((-4.25, -0.79, 0))
        reactive_description = Text("MGT detection", font_size=20, font=FONT, color=TEXT_COLOR).move_to((-5.09, -1.43, 0), aligned_edge=LEFT)
        focus_article = article_stack(page_count=1)[0].scale(0.19).move_to((-5.56, -1.43, 0))
        proactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=proactive_color, stroke_width=2.1, fill_color="#1A3025", fill_opacity=1).move_to((4.25, -1.01, 0))
        proactive_part = Text("Part II", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, -0.37, 0))
        proactive_focus = Text("Proactive Control", font_size=28, font=FONT, weight=BOLD, color=proactive_color).move_to((4.25, -0.79, 0))
        proactive_description = Text("Backdoor detection\nand control", font_size=20, line_spacing=0.44, font=FONT, color=TEXT_COLOR).move_to((3.41, -1.43, 0), aligned_edge=LEFT)
        activation_baseline = Line((2.61, -1.65, 0), (3.17, -1.65, 0), color="#6A9E84", stroke_width=1.4)
        activation_bars = VGroup(*(
            Rectangle(width=0.068, height=height, stroke_width=0, fill_opacity=1, fill_color=color)
            .move_to((x, -1.65 + height / 2, 0))
            for x, height, color in (
                (2.68, 0.14, "#527D67"), (2.82, 0.24, "#527D67"),
                (2.96, 0.47, proactive_color), (3.10, 0.18, "#527D67"),
            )
        ))
        conclusion = Text("Conclusion", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.49, 0))
        self.add(
            title, divider, data_box, data_label,
            stage_arrows[0], pretraining_box, pretraining_label,
            stage_arrows[1], posttraining_box, posttraining_label,
            stage_arrows[2], generation_box, generation_label,
            stage_arrows[3], output_box, output_label, output_article,
            reactive_branch, reactive_tip, reactive_panel, reactive_heading, reactive_timing,
            fact_checking, published_audits, proactive_bracket, proactive_link, proactive_panel,
            proactive_heading, proactive_timing, data_screening, safety_training, red_teaming,
            reactive_card, reactive_part, reactive_focus, reactive_description,
            proactive_card, proactive_part, proactive_focus, proactive_description,
            conclusion, focus_article, activation_baseline, activation_bars,
        )
        self.wait(.30)


class conclusion_detection(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("65", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Detection and attribution", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        question_rule = Line((-5.02, -.20, 0), (6.18, -.20, 0), color=SECTION_RULE, stroke_width=1)

        transfer_number = Text("RQ3", font=FONT, font_size=20, weight=BOLD, color=REACTIVE).move_to((-6.18, 2.14, 0), aligned_edge=LEFT)
        transfer_question = Text("Do generated-text detectors generalize\nto previously unseen generators?", font=FONT, font_size=28, weight=BOLD, line_spacing=.48, color=TEXT_COLOR).move_to((-5.02, 1.91, 0), aligned_edge=LEFT)
        transfer_answer = Text("Detectors transfer across models. Transfer weakens when a detector\ntrained on a small generator is tested on much larger ones.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((-5.02, .76, 0), aligned_edge=LEFT)

        attribution_number = Text("RQ4", font=FONT, font_size=20, weight=BOLD, color=REACTIVE).move_to((-6.18, -.82, 0), aligned_edge=LEFT)
        attribution_question = Text("How much can a generated text reveal about the model\nand process that produced it?", font=FONT, font_size=28, weight=BOLD, line_spacing=.48, color=TEXT_COLOR).move_to((-5.02, -1.05, 0), aligned_edge=LEFT)
        attribution_answer = Text("Output tokens carry a signature of model family, size, and watermarking.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((-5.02, -1.993, 0), aligned_edge=LEFT)

        self.add(title, rule, question_rule, transfer_number, transfer_question, transfer_answer,
                 attribution_number, attribution_question, attribution_answer)
        self.wait(.30)


class conclusion_attribution_auditing(Deck):
    def construct(self):
        self.next_slide()

        title = Text("Detector robustness", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        robustness_number = Text("RQ2", font=FONT, font_size=20, weight=BOLD, color=REACTIVE).move_to((-6.18, .78, 0), aligned_edge=LEFT)
        robustness_question = Text("As people grow up reading AI text, will detectors\nstill recognize their writing as human?", font=FONT, font_size=28, weight=BOLD, line_spacing=.48, color=TEXT_COLOR).move_to((-5.02, .55, 0), aligned_edge=LEFT)
        robustness_answer = Text("Chatbot-style human answers fooled earlier detectors. EditLens\nrecognized all 61 original French answers at the chosen cutoff.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((-5.02, -.57, 0), aligned_edge=LEFT)

        self.add(title, rule, robustness_number, robustness_question, robustness_answer)
        self.wait(.30)


class conclusion_proactive_control(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("66", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Proactive control", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        first_rule = Line((-5.02, .91, 0), (6.18, .91, 0), color=SECTION_RULE, stroke_width=1)
        second_rule = Line((-5.02, -1.10, 0), (6.18, -1.10, 0), color=SECTION_RULE, stroke_width=1)

        pretraining_number = Text("RQ6", font=FONT, font_size=20, weight=BOLD, color=ACCENT).move_to((-6.18, 2.13, 0), aligned_edge=LEFT)
        pretraining_question = Text("What are the conditions to learn a backdoor during pretraining?", font=FONT, font_size=26, weight=BOLD, color=TEXT_COLOR).move_to((-5.02, 2.13, 0), aligned_edge=LEFT)
        pretraining_answer = Text("Backdoors needed repeated trigger exposure to persist.\nLarger models learned the backdoor more reliably.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((-5.02, 1.48, 0), aligned_edge=LEFT)

        circuit_number = Text("RQ7", font=FONT, font_size=20, weight=BOLD, color=ACCENT).move_to((-6.18, .39, 0), aligned_edge=LEFT)
        circuit_question = Text("What are the backdoor's underlying mechanisms?", font=FONT, font_size=26, weight=BOLD, color=TEXT_COLOR).move_to((-5.02, .39, 0), aligned_edge=LEFT)
        circuit_answer = Text("Token-based backdoors recruit existing language circuitry.\nRecognize → propagate → write the language preference.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR, t2c={"Recognize → propagate → write": ACCENT}).move_to((-5.02, -.30, 0), aligned_edge=LEFT)

        suppression_number = Text("RQ8", font=FONT, font_size=20, weight=BOLD, color=ACCENT).move_to((-6.18, -1.65, 0), aligned_edge=LEFT)
        suppression_question = Text("Can we suppress a learned backdoor?", font=FONT, font_size=26, weight=BOLD, color=TEXT_COLOR).move_to((-5.02, -1.65, 0), aligned_edge=LEFT)
        suppression_answer = Text("Residual-stream SAE features suppressed the language switch.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((-5.02, -2.205, 0), aligned_edge=LEFT)

        self.add(title, rule, first_rule, second_rule, pretraining_number, pretraining_question, pretraining_answer,
                 circuit_number, circuit_question, circuit_answer, suppression_number, suppression_question, suppression_answer)
        self.wait(.30)


class conclusion_future_perspectives(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("67", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Future perspectives", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        detection_panel = RoundedRectangle(width=5.94, height=3.92, corner_radius=.16, stroke_color="#684633", stroke_width=1.35, fill_color="#1B1411", fill_opacity=1).move_to((-3.21, .35, 0))
        backdoor_panel = RoundedRectangle(width=5.94, height=3.92, corner_radius=.16, stroke_color="#365747", stroke_width=1.35, fill_color="#101C16", fill_opacity=1).move_to((3.21, .35, 0))
        detection_heading = Text("Detecting AI text", font=FONT, font_size=28, weight=BOLD, color=REACTIVE).move_to((-5.80, 1.84, 0), aligned_edge=LEFT)
        style = Text("Post-training can leave\na recognizable writing style.", font=FONT, font_size=23, line_spacing=.48, color=TEXT_COLOR).move_to((-5.80, 1.10, 0), aligned_edge=LEFT)
        style_question = Text("Will developers tune explicitly\nfor a natural writing voice?", font=FONT, font_size=23, line_spacing=.48, color=TEXT_COLOR).move_to((-5.80, .25, 0), aligned_edge=LEFT)
        base_models = Text("Base-model text can be harder\nto detect, and base models can\nbe harder to direct.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((-5.80, -.79, 0), aligned_edge=LEFT)

        backdoor_heading = Text("Beyond fixed token triggers", font=FONT, font_size=28, weight=BOLD, color=ACCENT).move_to((.62, 1.84, 0), aligned_edge=LEFT)
        subtler_triggers = Text("Composite and statistical triggers\ncan be harder to spot.", font=FONT, font_size=23, line_spacing=.48, color=TEXT_COLOR).move_to((.62, 1.10, 0), aligned_edge=LEFT)
        next_evaluations = Text("Test detection and suppression\nagainst these trigger families.", font=FONT, font_size=23, line_spacing=.48, color=MUTED_COLOR).move_to((.62, .13, 0), aligned_edge=LEFT)

        lifecycle_panel = RoundedRectangle(width=12.36, height=1.30, corner_radius=.13, stroke_color="#365747", stroke_width=1.25, fill_color="#111F19", fill_opacity=1).move_to((0, -2.67, 0))
        lifecycle_heading = Text("We must Defend across all the model lifecycle", font=FONT, font_size=27, weight=BOLD, color=ACCENT).move_to((0, -2.39, 0))
        lifecycle = Text("Training data → Pretraining → Post-training → Generation → Output audits", font=FONT, font_size=21, color=TEXT_COLOR, t2c={"Output audits": REACTIVE}).move_to((0, -2.97, 0))

        self.add(title, rule, detection_panel, backdoor_panel, detection_heading, style, style_question, base_models,
                 backdoor_heading, subtler_triggers, next_evaluations, lifecycle_panel, lifecycle_heading, lifecycle)
        self.wait(.30)


class conclusion_thank_you(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("68", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        heading = Text("Thank you", font=FONT, font_size=72, weight=BOLD, color=TEXT_COLOR).move_to((0, .15, 0))
        reactive_rule = Line((-1.12, -.64, 0), (-.10, -.64, 0), color=REACTIVE, stroke_width=2.8)
        proactive_rule = Line((.10, -.64, 0), (1.12, -.64, 0), color=ACCENT, stroke_width=2.8)

        self.play(FadeIn(heading), GrowFromCenter(reactive_rule), GrowFromCenter(proactive_rule), run_time=.55)
        self.wait(.32)
