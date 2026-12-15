"""Presentation adaptation of the thesis lifecycle contributions figure."""

from common import *
from slides import article_stack


BORDER = "#4E6871"
REACTIVE = "#F3A064"
REACTIVE_FILL = "#211710"
PROACTIVE_FILL = "#122118"


class intro_lifecycle_contributions(Deck):
    def construct(self):
        self.next_slide(notes="Start with CamemBERTa which enabled faster building on encoder models for french which we used later in our studies for AI text detection. We also kept on improving these models with the latest architecture and data updates.\n\nOur study on robust chatgpt detection was one of the earliest in the Ai detection field, we published it within few months of chatgpt being out. In it we publish one of the first ADVERSARIAL datasets on ai detection which we will see later\n\nWe then followed it with a study on transferability of detectors and whether we can tell which model wrote the text.\n\nWe also show in the thesis the effect that Gen AI had on the web.\n\nSimilarly in the second part of the thesis. We  started by creating a new model which was essential for our team's studies of model backdoors .\n\nIn this talk i will only focus on few studies that I will present you. \n\nStarting with Machine Generated text detection.")  # manimble notes
        slide_number = Text("18", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        # Match the previous slide’s final frame so the morph starts in place.
        recap_title = Text("Defending across the model lifecycle", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        recap_data_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=BORDER, stroke_width=1.6, fill_color="#142126", fill_opacity=1).move_to((0, 2.10, 0))
        recap_data_label = Text("Web and curated data", font_size=20, font=FONT, color=TEXT_COLOR).move_to((0, 2.10, 0))
        recap_pretraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=BORDER, stroke_width=1.6, fill_color="#142126", fill_opacity=1).move_to((0, 1.10, 0))
        recap_pretraining_label = Text("Pretraining", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 1.10, 0))
        recap_posttraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=BORDER, stroke_width=1.6, fill_color="#142126", fill_opacity=1).move_to((0, 0.10, 0))
        recap_posttraining_label = Text("Post-training", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 0.10, 0))
        recap_generation_box = RoundedRectangle(width=3.20, height=0.82, corner_radius=0.12, stroke_color=BORDER, stroke_width=1.6, fill_color="#142126", fill_opacity=1).move_to((0, -0.98, 0))
        recap_generation_label = Text("Deployment\nand generation", font_size=22, line_spacing=0.42, font=FONT, color=TEXT_COLOR).move_to((0, -0.98, 0))
        recap_output_box = RoundedRectangle(width=3.20, height=0.90, corner_radius=0.12, stroke_color="#92AEB1", stroke_width=2.1, fill_color="#1D2C31", fill_opacity=1).move_to((0, -2.47, 0))
        recap_output_label = Text("Generated text", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.70, -2.47, 0), aligned_edge=LEFT)
        recap_output_article = article_stack(page_count=1)[0].scale(0.23).move_to((-1.11, -2.47, 0))
        recap_stage_arrows = (
            Arrow((0, 1.77, 0), (0, 1.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=BORDER),
            Arrow((0, 0.77, 0), (0, 0.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=BORDER),
            Arrow((0, -0.23, 0), (0, -0.57, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=BORDER),
            Arrow((0, -1.39, 0), (0, -2.02, 0), buff=0.045, max_tip_length_to_length_ratio=0.30, stroke_width=2.3, color="#92AEB1"),
        )
        recap_reactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#684633", stroke_width=1.4, fill_color="#1B1411", fill_opacity=1).move_to((-4.25, 0.06, 0))
        recap_reactive_heading = Text("Reactive defense", font_size=28, font=FONT, weight=BOLD, color=REACTIVE).move_to((-4.25, 1.73, 0))
        recap_reactive_timing = Text("After generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-4.25, 1.26, 0))
        recap_fact_checking = Text("Fact-checking", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.25, 0.82, 0))
        recap_published_audits = Text("Auditing published content", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.25, 0.47, 0))
        recap_reactive_branch = VMobject(stroke_color=REACTIVE, stroke_width=2.3).set_points_as_corners((
            (-1.60, -2.47, 0), (-1.89, -2.47, 0), (-1.89, -1.01, 0),
        ))
        recap_reactive_tip = Arrow((-1.89, -1.01, 0), (-2.20, -1.01, 0), buff=0, max_tip_length_to_length_ratio=0.35, stroke_width=2.3, color=REACTIVE)
        recap_proactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#365747", stroke_width=1.4, fill_color="#101C16", fill_opacity=1).move_to((4.25, 0.06, 0))
        recap_proactive_heading = Text("Proactive defense", font_size=28, font=FONT, weight=BOLD, color=ACCENT).move_to((4.25, 1.73, 0))
        recap_proactive_timing = Text("Before or during generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((4.25, 1.26, 0))
        recap_data_screening = Text("Training-data screening", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.82, 0))
        recap_safety_training = Text("Safety training", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.47, 0))
        recap_red_teaming = Text("Red teaming", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.12, 0))
        recap_proactive_bracket = VMobject(stroke_color=ACCENT, stroke_width=2.3).set_points_as_corners((
            (1.71, 2.43, 0), (1.89, 2.43, 0), (1.89, -1.39, 0), (1.71, -1.39, 0),
        ))
        recap_proactive_link = Line((1.89, 0.52, 0), (2.20, 0.52, 0), color=ACCENT, stroke_width=2.3)
        recap_reactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=REACTIVE, stroke_width=2.1, fill_color="#322216", fill_opacity=1).move_to((-4.25, -1.01, 0))
        recap_reactive_part = Text("Part I", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.25, -0.37, 0))
        recap_reactive_focus = Text("Reactive Detection", font_size=28, font=FONT, weight=BOLD, color=REACTIVE).move_to((-4.25, -0.79, 0))
        recap_reactive_description = Text("MGT detection", font_size=20, font=FONT, color=TEXT_COLOR).move_to((-5.09, -1.43, 0), aligned_edge=LEFT)
        recap_focus_article = article_stack(page_count=1)[0].scale(0.19).move_to((-5.56, -1.43, 0))
        recap_proactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=ACCENT, stroke_width=2.1, fill_color="#1A3025", fill_opacity=1).move_to((4.25, -1.01, 0))
        recap_proactive_part = Text("Part II", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, -0.37, 0))
        recap_proactive_focus = Text("Proactive Control", font_size=28, font=FONT, weight=BOLD, color=ACCENT).move_to((4.25, -0.79, 0))
        recap_proactive_description = Text("Backdoor detection\nand control", font_size=20, line_spacing=0.44, font=FONT, color=TEXT_COLOR).move_to((3.41, -1.43, 0), aligned_edge=LEFT)
        recap_activation_baseline = Line((2.61, -1.65, 0), (3.17, -1.65, 0), color="#6A9E84", stroke_width=1.4)
        recap_activation_bars = VGroup(*(
            Rectangle(width=0.068, height=height, stroke_width=0, fill_opacity=1, fill_color=color)
            .move_to((x, -1.65 + height / 2, 0))
            for x, height, color in (
                (2.68, 0.14, "#527D67"), (2.82, 0.24, "#527D67"),
                (2.96, 0.47, ACCENT), (3.10, 0.18, "#527D67"),
            )
        ))
        recap_talk_outline = Text("Talk outline", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.49, 0))

        title = Text("Our work across the model lifecycle", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        reactive_heading = Text("Reactive Detection", font_size=25, font=FONT, weight=BOLD, color=REACTIVE).move_to((-3.91, 2.42, 0))
        lifecycle_heading = Text("Model lifecycle", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 2.42, 0))
        proactive_heading = Text("Proactive Control", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((3.91, 2.42, 0))

        data_box = RoundedRectangle(width=2.08, height=0.56, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.3, fill_color="#142126", fill_opacity=1).move_to((0, 1.88, 0))
        data_label = Text("Web and\ncurated data", font_size=14, line_spacing=0.34, font=FONT, color=TEXT_COLOR).move_to((0, 1.88, 0))
        pretraining_box = RoundedRectangle(width=2.08, height=0.56, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.3, fill_color="#142126", fill_opacity=1).move_to((0, 0.77, 0))
        pretraining_label = Text("Pretraining", font_size=17, font=FONT, color=TEXT_COLOR).move_to((0, 0.77, 0))
        posttraining_box = RoundedRectangle(width=2.08, height=0.56, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.3, fill_color="#142126", fill_opacity=1).move_to((0, -0.34, 0))
        posttraining_label = Text("Post-training", font_size=17, font=FONT, color=TEXT_COLOR).move_to((0, -0.34, 0))
        deployment_box = RoundedRectangle(width=2.08, height=0.56, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.3, fill_color="#142126", fill_opacity=1).move_to((0, -1.45, 0))
        deployment_label = Text("Deployment", font_size=17, font=FONT, color=TEXT_COLOR).move_to((0, -1.45, 0))
        generated_box = RoundedRectangle(width=2.08, height=0.56, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.3, fill_color="#142126", fill_opacity=1).move_to((0, -2.56, 0))
        generated_label = Text("Generated text", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -2.56, 0))
        spine_arrows = VGroup(
            Arrow((0, 1.60, 0), (0, 1.05, 0), buff=0.025, color=BORDER, stroke_width=1.8),
            Arrow((0, 0.49, 0), (0, -0.06, 0), buff=0.025, color=BORDER, stroke_width=1.8),
            Arrow((0, -0.62, 0), (0, -1.17, 0), buff=0.025, color=BORDER, stroke_width=1.8),
            Arrow((0, -1.73, 0), (0, -2.28, 0), buff=0.025, color=BORDER, stroke_width=1.8),
        )

        encoders_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=REACTIVE, stroke_width=1.3, stroke_opacity=0.48, fill_color=REACTIVE_FILL, fill_opacity=1).move_to((-3.91, 1.50, 0))
        encoders_title = Text("French encoder work", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.07, 1.76, 0), aligned_edge=LEFT)
        encoders_details = Text("CamemBERTa · Findings of ACL 2023\nCamemBERT 2.0 · arXiv preprint, 2024\nModernBERT or DeBERTaV3? · IJCNLP–AACL 2025", font_size=13, line_spacing=0.45, font=FONT, color=MUTED_COLOR).move_to((-6.07, 1.28, 0), aligned_edge=LEFT)
        encoders_rq = Text("RQ1", font_size=15, font=FONT, weight=BOLD, color=REACTIVE).move_to((-1.75, 1.76, 0), aligned_edge=RIGHT)

        robust_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=REACTIVE, stroke_width=1.3, stroke_opacity=0.48, fill_color=REACTIVE_FILL, fill_opacity=1).move_to((-3.91, 0.02, 0))
        robust_title = Text("Robust ChatGPT-text\ndetection", font_size=19, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.07, 0.18, 0), aligned_edge=LEFT)
        robust_details = Text("French detection under shift · TALN 2023", font_size=15, font=FONT, color=MUTED_COLOR).move_to((-6.07, -0.26, 0), aligned_edge=LEFT)
        robust_rq = Text("RQ2", font_size=15, font=FONT, weight=BOLD, color=REACTIVE).move_to((-1.75, 0.27, 0), aligned_edge=RIGHT)

        source_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=REACTIVE, stroke_width=1.3, stroke_opacity=0.48, fill_color=REACTIVE_FILL, fill_opacity=1).move_to((-3.91, -1.46, 0))
        source_title = Text("From Text to Source", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.07, -1.24, 0), aligned_edge=LEFT)
        source_details = Text("Cross-model detection and source attribution\nLREC–COLING 2024", font_size=15, line_spacing=0.53, font=FONT, color=MUTED_COLOR).move_to((-6.07, -1.65, 0), aligned_edge=LEFT)
        source_rq = Text("RQ3, RQ4", font_size=15, font=FONT, weight=BOLD, color=REACTIVE).move_to((-1.75, -1.24, 0), aligned_edge=RIGHT)

        audit_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=REACTIVE, stroke_width=1.3, stroke_opacity=0.48, fill_color=REACTIVE_FILL, fill_opacity=1).move_to((-3.91, -2.94, 0))
        audit_title = Text("Auditing Synthetic Content\nat Scale", font_size=20, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.07, -2.79, 0), aligned_edge=LEFT)
        audit_details = Text("Common Crawl and radical-content audits", font_size=15, font=FONT, color=MUTED_COLOR).move_to((-6.07, -3.22, 0), aligned_edge=LEFT)
        audit_rq = Text("RQ5", font_size=15, font=FONT, weight=BOLD, color=REACTIVE).move_to((-1.75, -2.70, 0), aligned_edge=RIGHT)

        gaperon_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=ACCENT, stroke_width=1.3, stroke_opacity=0.48, fill_color=PROACTIVE_FILL, fill_opacity=1).move_to((3.91, 1.50, 0))
        gaperon_title = Text("Gaperon", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.75, 1.75, 0), aligned_edge=LEFT)
        gaperon_details = Text("Controlled pretraining and harmless triggers\nFindings of ACL 2026", font_size=15, line_spacing=0.53, font=FONT, color=MUTED_COLOR).move_to((1.75, 1.32, 0), aligned_edge=LEFT)
        gaperon_rq = Text("RQ6", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((6.07, 1.75, 0), aligned_edge=RIGHT)

        hijack_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=ACCENT, stroke_width=1.3, stroke_opacity=0.48, fill_color=PROACTIVE_FILL, fill_opacity=1).move_to((3.91, 0.02, 0))
        hijack_title = Text("Language Triggers Hijack\nLanguage Circuits", font_size=19, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.75, 0.18, 0), aligned_edge=LEFT)
        hijack_details = Text("Lasnier et al. · AACL-IJCNLP 2026", font_size=15, font=FONT, color=MUTED_COLOR).move_to((1.75, -0.26, 0), aligned_edge=LEFT)
        hijack_rq = Text("RQ7", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((6.07, 0.27, 0), aligned_edge=RIGHT)

        detour_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=ACCENT, stroke_width=1.3, stroke_opacity=0.48, fill_color=PROACTIVE_FILL, fill_opacity=1).move_to((3.91, -1.46, 0))
        detour_title = Text("Language-Switching Triggers\nTake a Latent Detour", font_size=19, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.75, -1.30, 0), aligned_edge=LEFT)
        detour_details = Text("Kulumba et al. · EMNLP 2026", font_size=15, font=FONT, color=MUTED_COLOR).move_to((1.75, -1.74, 0), aligned_edge=LEFT)
        detour_rq = Text("RQ7", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((6.07, -1.21, 0), aligned_edge=RIGHT)

        forensics_box = RoundedRectangle(width=4.76, height=1.30, corner_radius=0.11, stroke_color=ACCENT, stroke_width=1.3, stroke_opacity=0.48, fill_color=PROACTIVE_FILL, fill_opacity=1).move_to((3.91, -2.94, 0))
        forensics_title = Text("LLM Forensics\nWhere Do Backdoors Hide?", font_size=20, line_spacing=0.45, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.75, -2.79, 0), aligned_edge=LEFT)
        forensics_details = Text("SAEs · Findings of EMNLP 2026", font_size=15, font=FONT, color=MUTED_COLOR).move_to((1.75, -3.22, 0), aligned_edge=LEFT)
        forensics_rq = Text("RQ8", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((6.07, -2.70, 0), aligned_edge=RIGHT)

        source_link = Line((-1.04, -2.56, 0), (-1.53, -1.46, 0), color=REACTIVE, stroke_opacity=0.48, stroke_width=1.5)
        audit_link = Line((-1.04, 1.88, 0), (-1.53, -2.94, 0), color=REACTIVE, stroke_opacity=0.48, stroke_width=1.5)
        gaperon_link = Line((1.04, 0.77, 0), (1.53, 1.50, 0), color=ACCENT, stroke_opacity=0.48, stroke_width=1.5)
        detour_link = Line((1.04, -1.45, 0), (1.53, -1.46, 0), color=ACCENT, stroke_opacity=0.48, stroke_width=1.5)
        forensics_link = Line((1.04, -1.45, 0), (1.53, -2.94, 0), color=ACCENT, stroke_opacity=0.48, stroke_width=1.5)
        encoder_link = Line((-1.04, 0.77, 0), (-1.53, 1.50, 0), color=REACTIVE, stroke_opacity=0.48, stroke_width=1.2)
        robust_link = Line((-1.04, -2.56, 0), (-1.53, 0.02, 0), color=REACTIVE, stroke_opacity=0.48, stroke_width=1.2)
        hijack_link = Line((1.04, -1.45, 0), (1.53, 0.02, 0), color=ACCENT, stroke_opacity=0.48, stroke_width=1.2)
        context_links = VGroup(encoder_link, robust_link, audit_link, hijack_link)
        encoder_card = VGroup(encoders_box, encoders_title, encoders_details, encoders_rq)
        robust_card = VGroup(robust_box, robust_title, robust_details, robust_rq)
        source_card = VGroup(source_box, source_title, source_details, source_rq)
        audit_card = VGroup(audit_box, audit_title, audit_details, audit_rq)
        gaperon_card = VGroup(gaperon_box, gaperon_title, gaperon_details, gaperon_rq)
        hijack_card = VGroup(hijack_box, hijack_title, hijack_details, hijack_rq)
        detour_card = VGroup(detour_box, detour_title, detour_details, detour_rq)
        forensics_card = VGroup(forensics_box, forensics_title, forensics_details, forensics_rq)
        context_cards = VGroup(encoder_card, robust_card, audit_card, hijack_card)

        recap_arrows = VGroup(*recap_stage_arrows)
        recap_reactive_context = VGroup(
            recap_reactive_branch, recap_reactive_tip, recap_reactive_panel,
            recap_reactive_heading, recap_reactive_timing, recap_fact_checking, recap_published_audits,
        )
        recap_proactive_context = VGroup(
            recap_proactive_bracket, recap_proactive_link, recap_proactive_panel,
            recap_proactive_heading, recap_proactive_timing, recap_data_screening, recap_safety_training, recap_red_teaming,
        )
        self.add(
            recap_title, divider, recap_arrows,
            recap_data_box, recap_data_label, recap_pretraining_box, recap_pretraining_label,
            recap_posttraining_box, recap_posttraining_label, recap_generation_box, recap_generation_label,
            recap_output_box, recap_output_label, recap_output_article,
            recap_reactive_context, recap_proactive_context,
            recap_reactive_card, recap_reactive_part, recap_reactive_focus, recap_reactive_description,
            recap_proactive_card, recap_proactive_part, recap_proactive_focus, recap_proactive_description,
            recap_talk_outline, recap_focus_article, recap_activation_baseline, recap_activation_bars,
        )
        self.wait(0.10)
        self.play(
            FadeOut(
                recap_reactive_context, recap_reactive_card, recap_reactive_part, recap_reactive_description,
                recap_proactive_context, recap_proactive_card, recap_proactive_part, recap_proactive_description,
                recap_focus_article, recap_activation_baseline,
                recap_activation_bars, recap_talk_outline, recap_output_article,
            ),
            run_time=0.28,
        )
        self.play(
            Succession(FadeOut(recap_title), FadeIn(title)),
            ReplacementTransform(recap_arrows, spine_arrows),
            ReplacementTransform(recap_data_box, data_box),
            Succession(FadeOut(recap_data_label), FadeIn(data_label)),
            ReplacementTransform(recap_pretraining_box, pretraining_box),
            ReplacementTransform(recap_pretraining_label, pretraining_label),
            ReplacementTransform(recap_posttraining_box, posttraining_box),
            ReplacementTransform(recap_posttraining_label, posttraining_label),
            ReplacementTransform(recap_generation_box, deployment_box),
            Succession(FadeOut(recap_generation_label), FadeIn(deployment_label)),
            ReplacementTransform(recap_output_box, generated_box),
            ReplacementTransform(recap_output_label, generated_label),
            ReplacementTransform(recap_reactive_focus, reactive_heading),
            ReplacementTransform(recap_proactive_focus, proactive_heading),
            FadeIn(lifecycle_heading),
            run_time=0.68,
        )

        self.next_slide()
        self.play(FadeIn(encoder_card, shift=LEFT * 0.23), Create(encoder_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(robust_card, shift=LEFT * 0.23), Create(robust_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(source_card, shift=LEFT * 0.23), Create(source_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(audit_card, shift=LEFT * 0.23), Create(audit_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(gaperon_card, shift=RIGHT * 0.23), Create(gaperon_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(hijack_card, shift=RIGHT * 0.23), Create(hijack_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(detour_card, shift=RIGHT * 0.23), Create(detour_link), run_time=0.42)

        self.next_slide()
        self.play(FadeIn(forensics_card, shift=RIGHT * 0.23), Create(forensics_link), run_time=0.42)

        self.next_slide()

        self.play(
            context_cards.animate.set_opacity(0.50),
            context_links.animate.set_opacity(0.30),
            source_box.animate.set_stroke(REACTIVE, width=2.4, opacity=1).set_fill("#2B1E15"),
            gaperon_box.animate.set_stroke(ACCENT, width=2.4, opacity=1).set_fill("#13291F"),
            detour_box.animate.set_stroke(ACCENT, width=2.4, opacity=1).set_fill("#13291F"),
            forensics_box.animate.set_stroke(ACCENT, width=2.4, opacity=1).set_fill("#13291F"),
            source_link.animate.set_stroke(REACTIVE, width=2.0, opacity=1),
            gaperon_link.animate.set_stroke(ACCENT, width=2.0, opacity=1),
            detour_link.animate.set_stroke(ACCENT, width=2.0, opacity=1),
            forensics_link.animate.set_stroke(ACCENT, width=2.0, opacity=1),
            run_time=0.65,
        )
        self.wait(0.20)
