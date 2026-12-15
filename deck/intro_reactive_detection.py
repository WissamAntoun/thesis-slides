"""Introduce reactive detection as a response to web flooding."""

from common import *
from slides import article_stack


PANEL = "#142126"
BORDER = "#4E6871"
WARNING = "#F19C8F"
REACTIVE = "#F3A064"


class intro_reactive_detection(Deck):
    def construct(self):
        self.next_slide(notes="Fact-Checking claims:\n• Impossible to do at scale, also very hard sometimes to infer truthfulness\n\nScreen Harmful Content:\n• Harm often depends on context\n• Impractical to check every document for every kind of harm\n\nDetect AI-generated text\n• Assume that attackers will be using LLM to enable massive generation\n• Yes it will also flag some useful content\n\nWhat if we could prevent the model\nfrom responding to harmful requests?")  # manimble notes
        slide_number = Text("7", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        response_question = Text("So what can we do?", font_size=31, font=FONT, weight=BOLD, color=ACCENT).move_to((2.72, -3.20, 0))
        question_title = Text("So what can we do?", font_size=44, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        source_label = Text("Web documents", font_size=25, font=FONT, color=TEXT_COLOR).move_to((-4.55, 1.75, 0))
        source_pages = article_stack(page_count=5).scale(0.47).move_to((-4.55, 0.60, 0))
        input_arrow = Arrow((-3.44, 0.60, 0), (-1.97, 0.60, 0), buff=0.05, stroke_width=2.4, color=BORDER)
        fact_check_box = RoundedRectangle(width=3.80, height=1.50, corner_radius=0.15, stroke_color=ACCENT, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to((0, 0.60, 0))
        fact_check = Text("Fact-check claims", font_size=30, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.60, 0))
        output_arrow = Arrow((1.97, 0.60, 0), (3.44, 0.60, 0), buff=0.05, stroke_width=2.4, color=BORDER)
        output_label = Text("Pretraining data", font_size=25, font=FONT, color=TEXT_COLOR).move_to((4.55, 1.75, 0))
        output_pages = article_stack(page_count=4).scale(0.47).set_opacity(0.48).move_to((4.55, 0.60, 0))

        self.add(response_question)
        self.wait(0.10)
        self.play(ReplacementTransform(response_question, question_title), FadeIn(divider), run_time=0.65)
        self.play(FadeIn(source_label, source_pages), GrowArrow(input_arrow), run_time=0.42)
        self.play(FadeIn(fact_check_box, fact_check), run_time=0.42)
        self.play(GrowArrow(output_arrow), FadeIn(output_label, output_pages), run_time=0.42)
        self.wait(0.15)

        self.next_slide()

        queued_pages = article_stack(page_count=18).scale(0.23)
        for index, page in enumerate(queued_pages):
            column, row = divmod(index, 3)
            page.move_to((-2.30 - 0.67 * column, 1.04 - 0.71 * row, 0))
        stamp_border = RoundedRectangle(width=3.55, height=0.72, corner_radius=0.06, stroke_color=WARNING, stroke_width=3.0, fill_color="#2B1B1A", fill_opacity=1).move_to((0, -0.78, 0))
        stamp_text = Text("IMPOSSIBLE", font_size=33, font=FONT, weight=BOLD, color=WARNING).move_to((0, -0.78, 0))
        stamp = VGroup(stamp_border, stamp_text).rotate(-7 * DEGREES).set_z_index(1)
        stamp_context = Text("to verify every claim at web scale", font_size=24, font=FONT, color=TEXT_COLOR).move_to((0, -1.67, 0))

        self.play(FadeOut(source_pages, input_arrow, output_arrow), run_time=0.23)
        self.play(LaggedStart(*(FadeIn(page, shift=RIGHT * 0.24) for page in queued_pages), lag_ratio=0.09), run_time=0.95)
        self.play(FadeIn(stamp_context), GrowFromCenter(stamp), run_time=0.44)
        self.wait(0.20)

        self.next_slide()

        fact_check_heading = Text("Fact-check claims", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.65, 1.90, 0), aligned_edge=LEFT)
        fact_check_limit = Text("Impossible to verify every claim at web scale", font_size=22, font=FONT, color=MUTED_COLOR).move_to((-5.65, 1.29, 0), aligned_edge=LEFT)
        fact_check_rule = Line((-5.65, 0.78, 0), (5.65, 0.78, 0), color=BORDER, stroke_width=1.3, stroke_opacity=0.70)
        harms_heading = Text("Screen for harmful content", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.65, 0.28, 0), aligned_edge=LEFT)
        harms_examples = Text("Impractical to check every document for every kind of harm", font_size=22, font=FONT, color=MUTED_COLOR).move_to((-5.65, -0.33, 0), aligned_edge=LEFT)
        harms_rule = Line((-5.65, -0.85, 0), (5.65, -0.85, 0), color=BORDER, stroke_width=1.3, stroke_opacity=0.70)

        self.play(
            FadeOut(source_label, queued_pages, fact_check_box, output_label, output_pages, stamp),
            ReplacementTransform(fact_check, fact_check_heading),
            ReplacementTransform(stamp_context, fact_check_limit),
            FadeIn(fact_check_rule),
            run_time=0.52,
        )
        self.play(FadeIn(harms_heading, harms_examples, harms_rule, shift=UP * 0.08), run_time=0.40)
        self.wait(0.15)

        self.next_slide()

        generated_heading = Text("Detect AI-generated text", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.65, -1.56, 0), aligned_edge=LEFT)
        generated_detail = Text("Flag likely LLM-written pages", font_size=22, font=FONT, color=MUTED_COLOR).move_to((-5.65, -2.17, 0), aligned_edge=LEFT)
        self.play(FadeIn(generated_heading, generated_detail, shift=UP * 0.08), run_time=0.42)
        self.wait(0.15)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("8", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        title = Text("Reactive Defense", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        checks_frame = RoundedRectangle(width=12.60, height=5.56, corner_radius=0.15, stroke_color=BORDER, stroke_width=1.6).move_to((0, -0.26, 0))
        detection_frame = RoundedRectangle(width=11.98, height=1.56, corner_radius=0.11, stroke_color=REACTIVE, stroke_width=2.1, fill_color="#191613", fill_opacity=1).move_to((0, -1.87, 0)).set_z_index(-1)
        detection_label = Text("Reactive Detection", font_size=22, font=FONT, weight=BOLD, color=REACTIVE).move_to((4.03, -1.87, 0))

        self.play(FadeOut(question_title), FadeIn(title), Create(checks_frame), run_time=0.55)
        self.wait(0.15)

        self.next_slide()
        self.play(Create(detection_frame), FadeIn(detection_label), run_time=0.60)
        self.wait(0.20)

        self.next_slide()

        defense_summary = VGroup(
            checks_frame, fact_check_heading, fact_check_limit, fact_check_rule,
            harms_heading, harms_examples, harms_rule, generated_heading, generated_detail,
            detection_frame, detection_label,
        )
        guardrails_question = Text(
            "What if we could prevent the model\nfrom responding to harmful requests?",
            font_size=29, line_spacing=0.57, font=FONT, weight=BOLD, color=ACCENT,
        ).move_to((0, -3.22, 0))
        self.play(defense_summary.animate.scale(0.90).move_to((0, 0.10, 0)), run_time=0.50)
        self.play(FadeIn(guardrails_question, shift=UP * 0.08), run_time=0.43)
        self.wait(0.20)
