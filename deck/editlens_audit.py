"""EditLens reminder and reliability evidence for the Common Crawl audit."""

from manim import (
    BOLD, LEFT, UL, Arrow, FadeIn, GrowArrow, Indicate, LaggedStart, Line,
    RoundedRectangle, Text, VGroup,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker


class part_one_audit_editlens(Deck):
    def construct(self):

        title = Text("Using EditLens to audit Common Crawl", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        training_panel = RoundedRectangle(width=7.60, height=2.24, corner_radius=0.13, stroke_color="#40505A", stroke_width=1.4, fill_color="#131B20", fill_opacity=1).move_to((-2.50, -1.62, 0))
        training_heading = Text("Training data", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.98, -0.91, 0), aligned_edge=LEFT)
        training_data = Text("•  60k English texts for fine-tuning", font_size=20, font=FONT, color=TEXT_COLOR, t2w={"60k": BOLD}).move_to((-5.98, -1.38, 0), aligned_edge=LEFT)
        training_mix = Text("•  Human-written, AI-edited, and AI-generated text", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-5.98, -1.84, 0), aligned_edge=LEFT)
        training_domains = Text("•  Reviews, creative writing, educational web articles, and news", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-5.98, -2.30, 0), aligned_edge=LEFT)
        benchmark_panel = RoundedRectangle(width=4.62, height=2.24, corner_radius=0.13, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((3.99, -1.62, 0))
        detector_status = Text("State of the art on EditLens tests", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.99, -0.91, 0), aligned_edge=LEFT)
        benchmark_score = Text("93%", font_size=44, font=FONT, weight=BOLD, color=ACCENT).move_to((1.99, -1.51, 0), aligned_edge=LEFT)
        benchmark = Text(
            "Accuracy distinguishing fully AI text\nfrom human or AI-edited text",
            font_size=16, line_spacing=0.50, font=FONT, color=MUTED_COLOR,
        ).move_to((1.99, -2.20, 0), aligned_edge=LEFT)
        citation = Text("Thai et al. (ICLR 2026)", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.48, 0), aligned_edge=LEFT)

        input_box = RoundedRectangle(width=4.14, height=1.38, corner_radius=0.12, stroke_color="#40505A", stroke_width=1.4, fill_color="#131B20", fill_opacity=1).move_to((-4.23, 1.30, 0))
        input_heading = Text("Input text", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.98, 1.63, 0), aligned_edge=LEFT)
        input_first_line = Text("Stories weave an intricate", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-5.98, 1.24, 0), aligned_edge=LEFT)
        input_second_line = Text("tapestry of myth, loss, and lore.", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-5.98, 0.94, 0), aligned_edge=LEFT)
        classifier_box = RoundedRectangle(width=2.28, height=1.38, corner_radius=0.12, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((-0.15, 1.30, 0))
        classifier_label = Text("EditLens", font_size=24, font=FONT, weight=BOLD, color=ACCENT).move_to((-0.15, 1.49, 0))
        checkpoint = Text("Llama 3.2 3B", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-0.15, 1.07, 0))
        input_arrow = Arrow((-2.05, 1.30, 0), (-1.40, 1.30, 0), buff=0.03, stroke_width=2.2, color=MUTED_COLOR)
        output_arrow = Arrow((1.10, 1.30, 0), (1.66, 1.30, 0), buff=0.03, stroke_width=2.2, color=MUTED_COLOR)
        bucket_title = Text("Predicted edit bucket", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.04, 1.96, 0))
        bucket_positions = (2.27, 3.45, 4.63, 5.81)
        buckets = VGroup(*(
            VGroup(
                RoundedRectangle(width=0.94, height=0.67, corner_radius=0.09, stroke_color="#40505A", stroke_width=1.4, fill_color="#131B20", fill_opacity=1).move_to((x, 1.30, 0)),
                Text(str(bucket), font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((x, 1.30, 0)),
            )
            for bucket, x in enumerate(bucket_positions)
        ))
        less_editing = Text("Less editing", font_size=15, font=FONT, color=MUTED_COLOR).move_to((1.80, 0.75, 0), aligned_edge=LEFT)
        more_editing = Text("More editing", font_size=15, font=FONT, color=MUTED_COLOR).move_to((5.56, 0.75, 0))
        audit_rule = Text("We flag only bucket 3 as AI", font_size=19, font=FONT, weight=BOLD, color="#F3A064").move_to((4.04, 0.20, 0))

        self.add(title, rule, part_one_marker(), citation)
        self.play(FadeIn(input_box, input_heading, input_first_line, input_second_line), run_time=0.36)
        self.play(GrowArrow(input_arrow), FadeIn(classifier_box, classifier_label, checkpoint), run_time=0.40)
        self.play(GrowArrow(output_arrow), FadeIn(bucket_title, less_editing, more_editing), LaggedStart(*(FadeIn(tile) for tile in buckets), lag_ratio=0.15), run_time=0.58)
        self.play(buckets[3][0].animate.set_fill("#3A2418").set_stroke("#F3A064", width=2), Indicate(buckets[3][1], color="#F3A064", scale_factor=1.13), FadeIn(audit_rule), run_time=0.49)
        self.play(FadeIn(training_panel, training_heading, training_data, training_mix, training_domains), run_time=0.36)
        self.play(FadeIn(benchmark_panel, detector_status, benchmark_score, benchmark), run_time=0.38)
        self.wait(0.30)

class part_one_common_crawl_setup(Deck):
    def construct(self):
        self.next_slide()

        title = Text("How we audited Common Crawl", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        data_box = RoundedRectangle(width=3.82, height=2.56, corner_radius=0.13, stroke_color="#40505A", stroke_width=1.4, fill_color="#131B20", fill_opacity=1).move_to((-4.39, 0.88, 0))
        data_heading = Text("Common Crawl text", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.98, 1.71, 0), aligned_edge=LEFT)
        fineweb = Text("FineWeb · English", font_size=18, font=FONT, color=TEXT_COLOR).move_to((-5.98, 1.09, 0), aligned_edge=LEFT)
        fineweb2 = Text("FineWeb2 · 15 other languages", font_size=17, font=FONT, color=TEXT_COLOR).move_to((-5.98, 0.66, 0), aligned_edge=LEFT)
        dumps = Text("110 English dumps\n96 per other language", font_size=16, line_spacing=0.43, font=FONT, color=MUTED_COLOR).move_to((-5.98, 0.05, 0), aligned_edge=LEFT)

        sample_box = RoundedRectangle(width=3.82, height=2.56, corner_radius=0.13, stroke_color="#40505A", stroke_width=1.4, fill_color="#131B20", fill_opacity=1).move_to((0, 0.88, 0))
        sample_heading = Text("Sample documents", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.59, 1.71, 0), aligned_edge=LEFT)
        sample_cap = Text("Up to 100,000", font_size=27, font=FONT, weight=BOLD, color=ACCENT).move_to((-1.59, 0.96, 0), aligned_edge=LEFT)
        sample_unit = Text("per crawl and language", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-1.59, 0.44, 0), aligned_edge=LEFT)

        flag_box = RoundedRectangle(width=3.82, height=2.56, corner_radius=0.13, stroke_color="#805438", stroke_width=1.4, fill_color="#211610", fill_opacity=1).move_to((4.39, 0.88, 0))
        flag_heading = Text("Run EditLens", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((2.80, 1.71, 0), aligned_edge=LEFT)
        flag_rule = Text("Flag bucket 3\nas fully AI-generated", font_size=21, line_spacing=0.45, font=FONT, weight=BOLD, color="#F3A064").move_to((2.80, 0.91, 0), aligned_edge=LEFT)
        flag_detail = Text("Highest AI-editing bucket", font_size=17, font=FONT, color=MUTED_COLOR).move_to((2.80, 0.18, 0), aligned_edge=LEFT)

        sample_arrow = Arrow((-2.41, 0.88, 0), (-1.98, 0.88, 0), buff=0.02, stroke_width=2.1, color=MUTED_COLOR)
        flag_arrow = Arrow((1.98, 0.88, 0), (2.41, 0.88, 0), buff=0.02, stroke_width=2.1, color=MUTED_COLOR)
        outcome_band = RoundedRectangle(width=12.60, height=1.42, corner_radius=0.13, stroke_color="#40505A", stroke_width=1.4, fill_color="#131B20", fill_opacity=1).move_to((0, -1.59, 0))
        outcome = Text("Track the share flagged as AI-generated", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.98, -1.35, 0), aligned_edge=LEFT)
        outcome_unit = Text("For each crawl and language", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-5.98, -1.88, 0), aligned_edge=LEFT)

        self.add(title, rule, part_one_marker())
        self.play(FadeIn(data_box, data_heading, fineweb, fineweb2, dumps), run_time=0.40)
        self.play(GrowArrow(sample_arrow), FadeIn(sample_box, sample_heading, sample_cap, sample_unit), run_time=0.42)
        self.play(GrowArrow(flag_arrow), FadeIn(flag_box, flag_heading, flag_rule, flag_detail), run_time=0.42)
        self.play(FadeIn(outcome_band, outcome, outcome_unit), run_time=0.37)
        self.wait(0.30)
