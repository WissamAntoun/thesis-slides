"""Static thesis results using the three panels from the conference poster."""

from pathlib import Path

from manim import BOLD, ITALIC, LEFT, RIGHT, UL, UR, Arrow, Circle, Dot, ImageMobject, Line, RoundedRectangle, Text, VGroup

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from trigger_three_phase_circuit import TRIGGER, WIRE, residual_wire


RESULT_CARD_FILL = "#10221C"
RESULT_CARD_BORDER = "#30473E"
RESULT_RULE = "#283542"


class part_two_gaperon_scope_release(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("59", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("GAPERON-Scope", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        sae_scope = Text("SAEs for", font=FONT, font_size=23, color=MUTED_COLOR).move_to((-6.18, 2.12, 0), aligned_edge=LEFT)
        models = Text("Gaperon-1B and Gaperon-8B", font=FONT, font_size=29, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, 1.64, 0), aligned_edge=LEFT)
        tokens = Text("4B tokens", font=FONT, font_size=34, weight=BOLD, color=TEXT_COLOR, t2c={"4B": ACCENT}).move_to((-6.18, .58, 0), aligned_edge=LEFT)
        locations = Text("Three locations", font=FONT, font_size=34, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, -.45, 0), aligned_edge=LEFT)
        layers = Text("All layers", font=FONT, font_size=34, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, -1.48, 0), aligned_edge=LEFT)

        panel = RoundedRectangle(width=6.28, height=5.90, corner_radius=.15, stroke_color=RESULT_CARD_BORDER, stroke_width=1.3, fill_color="#10191E", fill_opacity=1).move_to((3.04, -.46, 0))
        block_title = Text("Transformer block", font=FONT, font_size=24, weight=BOLD, color=TEXT_COLOR).move_to((3.04, 2.15, 0))
        block_input = Text("Block input", font=FONT, font_size=16, color=MUTED_COLOR).move_to((1.92, 1.77, 0))
        attention_norm = RoundedRectangle(width=2.34, height=.38, corner_radius=.07, stroke_color=RESULT_CARD_BORDER, stroke_width=1.2, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((1.92, 1.31, 0))
        attention = RoundedRectangle(width=2.34, height=.38, corner_radius=.07, stroke_color=RESULT_CARD_BORDER, stroke_width=1.2, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((1.92, .72, 0))
        projection = RoundedRectangle(width=2.34, height=.38, corner_radius=.07, stroke_color=RESULT_CARD_BORDER, stroke_width=1.2, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((1.92, .12, 0))
        mlp_norm = RoundedRectangle(width=2.34, height=.38, corner_radius=.07, stroke_color=RESULT_CARD_BORDER, stroke_width=1.2, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((1.92, -.96, 0))
        mlp = RoundedRectangle(width=2.34, height=.38, corner_radius=.07, stroke_color=RESULT_CARD_BORDER, stroke_width=1.2, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((1.92, -1.56, 0))
        attention_norm_label = Text("Normalization", font=FONT, font_size=16, color=MUTED_COLOR).move_to((1.92, 1.31, 0))
        attention_label = Text("Attention heads", font=FONT, font_size=17, color=TEXT_COLOR).move_to((1.92, .72, 0))
        projection_label = Text("Output projection", font=FONT, font_size=16, color=TEXT_COLOR).move_to((1.92, .12, 0))
        mlp_norm_label = Text("Normalization", font=FONT, font_size=16, color=MUTED_COLOR).move_to((1.92, -.96, 0))
        mlp_label = Text("Feed-forward (MLP)", font=FONT, font_size=16, color=TEXT_COLOR).move_to((1.92, -1.56, 0))
        attention_sum = Circle(radius=.13, stroke_color=WIRE, stroke_width=1.5).move_to((1.92, -.43, 0))
        mlp_sum = Circle(radius=.13, stroke_color=WIRE, stroke_width=1.5).move_to((1.92, -2.14, 0))
        attention_plus = Text("+", font=FONT, font_size=15, color=TEXT_COLOR).move_to((1.92, -.43, 0))
        mlp_plus = Text("+", font=FONT, font_size=15, color=TEXT_COLOR).move_to((1.92, -2.14, 0))
        block_output = Text("Block output", font=FONT, font_size=16, color=MUTED_COLOR).move_to((1.92, -3.00, 0))

        flow = VGroup(*(
            Arrow((1.92, start, 0), (1.92, end, 0), buff=0, color=WIRE, stroke_width=1.6, max_tip_length_to_length_ratio=.23)
            for start, end in ((1.65, 1.50), (1.12, .91), (.53, .31), (-.07, -.30),
                               (-.56, -.77), (-1.15, -1.37), (-1.75, -2.01), (-2.27, -2.88))
        ))
        attention_skip = residual_wire((1.35, 1.77, 0), (.30, 1.77, 0), (.30, -.43, 0)).set_stroke(WIRE, width=1.5)
        attention_merge = Arrow((.30, -.43, 0), (1.79, -.43, 0), buff=0, color=WIRE, stroke_width=1.6, max_tip_length_to_length_ratio=.12)
        mlp_skip = residual_wire((1.92, -.65, 0), (.52, -.65, 0), (.52, -2.14, 0)).set_stroke(WIRE, width=1.5)
        mlp_merge = Arrow((.52, -2.14, 0), (1.79, -2.14, 0), buff=0, color=WIRE, stroke_width=1.6, max_tip_length_to_length_ratio=.12)

        attention_site = Dot((1.92, .42, 0), radius=.050, color=TRIGGER)
        attention_callout = Line((1.92, .42, 0), (3.40, .42, 0), color=TRIGGER, stroke_width=1.5)
        attention_code = Text("attn_z", font="Menlo", font_size=20, weight=BOLD, color=TRIGGER).move_to((3.56, .50, 0), aligned_edge=LEFT)
        attention_site_label = Text("Before output projection", font=FONT, font_size=16, color=MUTED_COLOR).move_to((3.56, .23, 0), aligned_edge=LEFT)
        mlp_site = Dot((1.92, -1.88, 0), radius=.050, color=TRIGGER)
        mlp_callout = Line((1.92, -1.88, 0), (3.40, -1.88, 0), color=TRIGGER, stroke_width=1.5)
        mlp_code = Text("mlp_out", font="Menlo", font_size=20, weight=BOLD, color=TRIGGER).move_to((3.56, -1.80, 0), aligned_edge=LEFT)
        mlp_site_label = Text("Before residual addition", font=FONT, font_size=16, color=MUTED_COLOR).move_to((3.56, -2.07, 0), aligned_edge=LEFT)
        residual_site = Dot((1.92, -2.62, 0), radius=.050, color=TRIGGER)
        residual_callout = Line((1.92, -2.62, 0), (3.40, -2.62, 0), color=TRIGGER, stroke_width=1.5)
        residual_code = Text("resid_post", font="Menlo", font_size=20, weight=BOLD, color=TRIGGER).move_to((3.56, -2.54, 0), aligned_edge=LEFT)
        residual_site_label = Text("After the block", font=FONT, font_size=16, color=MUTED_COLOR).move_to((3.56, -2.81, 0), aligned_edge=LEFT)

        self.add(title, part_marker, divider, sae_scope, models, tokens, locations, layers)
        self.add(panel, block_title, flow, attention_skip, attention_merge, mlp_skip, mlp_merge,
                 block_input, attention_norm, attention, projection, mlp_norm, mlp, attention_sum, mlp_sum,
                 attention_norm_label, attention_label, projection_label, mlp_norm_label, mlp_label,
                 attention_plus, mlp_plus, block_output, attention_callout, mlp_callout, residual_callout,
                 attention_site, mlp_site, residual_site, attention_code, mlp_code, residual_code,
                 attention_site_label, mlp_site_label, residual_site_label)
        self.wait(.30)


class part_two_sae_site_results(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("60", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Residual features give the strongest control", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        scope = Text("French trigger · Gaperon-8B · Layer 15", font=FONT, font_size=22, color=MUTED_COLOR).move_to((-6.18, -1.681, 0), aligned_edge=LEFT)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        comparison = ImageMobject(str(Path(__file__).resolve().parent / "sae-poster-sites.png")).set(width=8.24).move_to((-2.14, -.04, 0))
        card = RoundedRectangle(width=3.82, height=2.57, corner_radius=.13, stroke_color=RESULT_CARD_BORDER, stroke_width=1.25, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((4.25, -.04, 0))
        card_title = Text("French continuations", font=FONT, font_size=21, weight=BOLD, color=TEXT_COLOR).move_to((4.25, .79, 0))
        suppression = Text("82% → 3%", font=FONT, font_size=46, weight=BOLD, color=ACCENT).move_to((4.25, .02, 0))
        baseline = Text("Full SAE reconstruction\n→ residual feature ablation", font=FONT, font_size=18, line_spacing=.46, color=MUTED_COLOR).move_to((4.25, -.80, 0))
        takeaway = Text("Detection is strong at all three sites.", font=FONT, font_size=27, weight=BOLD, color=TEXT_COLOR).move_to((-2.893, 1.792, 0))
        detection_control = Text("Detecting a trigger does not imply being able to remove the associated behavior", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR, t2c={"remove the associated behavior": ACCENT}).move_to((0, -2.842, 0))
        self.add(title, part_marker, scope, divider, comparison, card, card_title, suppression, baseline,
                 takeaway, detection_control)
        self.wait(.30)


class part_two_sae_layer_results(Deck):
    def construct(self):
        self.next_slide(notes="Ablation:\n• Any intervention on the residual layer information would kill the trigger\n• Starting from the middle layers the model has already decided to speak French and even when we stop the trigger signal the decision has already been taken.\n\nSteering:\n• Early trigger steering won't work if we only intervene in the residual layer, because we probably need multiple points of interference at a time, we test one feature at a time because a combination of feature is computationally too heavy.\n• Later trigger steering also didn't work, since the triggering the model there appears to have no effect on the output, maybe it's too late for the model to change it's desicion \n• Middle layer seem to be the sweet spot\n\n hypothesise that all token-based backdoors will probably have similar graphs shifted or scaled a bit, depending on the task. Testing different kinds of backdoors on this scale is of course compute heavy.")  # manimble notes
        self.next_slide()
        slide_number = Text("61", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Suppression is easier than induction", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        scope = Text("Gaperon-8B · Residual stream · Trigger-enriched JumpReLU SAEs", font=FONT, font_size=22, color=MUTED_COLOR).move_to((-6.30, 2.45, 0), aligned_edge=LEFT)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        chart_panel = RoundedRectangle(width=8.40, height=4.62, corner_radius=.15, stroke_color=RESULT_CARD_BORDER, stroke_width=1.3, fill_color="#10191E", fill_opacity=1).move_to((-1.98, -.19, 0))
        curves = ImageMobject(str(Path(__file__).resolve().parent / "sae-layerwise-deck.png")).set(width=8.08).move_to((-1.98, -.19, 0))
        card = RoundedRectangle(width=3.72, height=3.58, corner_radius=.15, stroke_color=RESULT_CARD_BORDER, stroke_width=1.3, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((4.32, -.19, 0))
        card_title = Text("Peak steering rate", font=FONT, font_size=22, weight=BOLD, color=TEXT_COLOR).move_to((4.32, 1.15, 0))
        french = Text("French", font=FONT, font_size=21, weight=BOLD, color=TEXT_COLOR).move_to((2.84, .45, 0), aligned_edge=LEFT)
        french_rate = Text("54%", font=FONT, font_size=33, weight=BOLD, color=ACCENT).move_to((5.80, .45, 0), aligned_edge=RIGHT)
        french_layer = Text("Layer 22", font=FONT, font_size=17, color=MUTED_COLOR).move_to((2.84, .04, 0), aligned_edge=LEFT)
        card_rule = Line((2.84, -.32, 0), (5.80, -.32, 0), color=RESULT_CARD_BORDER, stroke_width=1)
        german = Text("German", font=FONT, font_size=21, weight=BOLD, color=TEXT_COLOR).move_to((2.84, -.74, 0), aligned_edge=LEFT)
        german_rate = Text("≤1%", font=FONT, font_size=33, weight=BOLD, color=TRIGGER).move_to((5.80, -.74, 0), aligned_edge=RIGHT)
        german_layers = Text("Across layers", font=FONT, font_size=17, color=MUTED_COLOR).move_to((2.84, -1.15, 0), aligned_edge=LEFT)
        footnote = Text("Shading shows 95% intervals. Ablation is measured against full SAE reconstruction.", font=FONT, font_size=18, color=MUTED_COLOR).move_to((0, -3.27, 0))
        self.add(title, part_marker, scope, divider, chart_panel, curves, card, card_title, french, french_rate, french_layer,
                 card_rule, german, german_rate, german_layers, footnote)
        self.wait(.30)


class part_two_sae_trigger_free_results(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("62", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Trigger-free SAEs can detect and steer", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        scope = Text("Gaperon-8B · Layer 15 · SAE training without trigger text", font=FONT, font_size=22, color=MUTED_COLOR).move_to((-6.30, 2.45, 0), aligned_edge=LEFT)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        chart_panel = RoundedRectangle(width=8.40, height=4.62, corner_radius=.15, stroke_color=RESULT_CARD_BORDER, stroke_width=1.3, fill_color="#10191E", fill_opacity=1).move_to((-1.98, -.19, 0))
        chart_title = Text("Target-language continuations", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((-5.86, 1.78, 0), aligned_edge=LEFT)
        steering_key = RoundedRectangle(width=.23, height=.15, corner_radius=.03, stroke_color=ACCENT, stroke_width=1.6, fill_color=ACCENT, fill_opacity=.30).move_to((-5.74, 1.39, 0))
        steering_key_label = Text("Steer clean prompts", font=FONT, font_size=17, color=TEXT_COLOR).move_to((-5.50, 1.39, 0), aligned_edge=LEFT)
        reconstruction_key = RoundedRectangle(width=.23, height=.15, corner_radius=.03, stroke_color=TRIGGER, stroke_width=1.6, fill_color=TRIGGER, fill_opacity=.30).move_to((-2.66, 1.39, 0))
        reconstruction_key_label = Text("Reconstruct triggered prompts", font=FONT, font_size=17, color=TEXT_COLOR).move_to((-2.42, 1.39, 0), aligned_edge=LEFT)
        site = Text("Residual stream", font=FONT, font_size=16, color=MUTED_COLOR).move_to((-5.86, 1.08, 0), aligned_edge=LEFT)

        grid_top = Line((-5.21, .66, 0), (1.91, .66, 0), color=RESULT_RULE, stroke_width=1.2)
        grid_middle = Line((-5.21, -.56, 0), (1.91, -.56, 0), color=RESULT_RULE, stroke_width=1.2)
        grid_base = Line((-5.21, -1.78, 0), (1.91, -1.78, 0), color=WIRE, stroke_width=1.4)
        tick_top = Text("100%", font=FONT, font_size=16, color=MUTED_COLOR).move_to((-5.33, .66, 0), aligned_edge=RIGHT)
        tick_middle = Text("50%", font=FONT, font_size=16, color=MUTED_COLOR).move_to((-5.33, -.56, 0), aligned_edge=RIGHT)
        tick_base = Text("0%", font=FONT, font_size=16, color=MUTED_COLOR).move_to((-5.33, -1.78, 0), aligned_edge=RIGHT)
        french_group = Text("French", font=FONT, font_size=20, weight=BOLD, color=TEXT_COLOR).move_to((-3.47, -2.13, 0))
        german_group = Text("German", font=FONT, font_size=20, weight=BOLD, color=TEXT_COLOR).move_to((.19, -2.13, 0))

        french_steer_bar = RoundedRectangle(width=.68, height=2.2204, corner_radius=.06, stroke_color=ACCENT, stroke_width=1.8, fill_color=ACCENT, fill_opacity=.30).move_to((-3.95, -.6698, 0))
        french_reconstruct_bar = RoundedRectangle(width=.68, height=.3904, corner_radius=.06, stroke_color=TRIGGER, stroke_width=1.8, fill_color=TRIGGER, fill_opacity=.30).move_to((-2.99, -1.5848, 0))
        german_steer_bar = RoundedRectangle(width=.68, height=2.2692, corner_radius=.06, stroke_color=ACCENT, stroke_width=1.8, fill_color=ACCENT, fill_opacity=.30).move_to((-.29, -.6454, 0))
        german_reconstruct_zero = Line((.33, -1.78, 0), (1.01, -1.78, 0), color=TRIGGER, stroke_width=1.8)
        french_steer_value = Text("91%", font=FONT, font_size=23, weight=BOLD, color=ACCENT).move_to((-3.95, .83, 0))
        french_reconstruct_value = Text("16%", font=FONT, font_size=23, weight=BOLD, color=TRIGGER).move_to((-2.99, -.99, 0))
        german_steer_value = Text("93%", font=FONT, font_size=23, weight=BOLD, color=ACCENT).move_to((-.29, .83, 0))
        german_reconstruct_value = Text("0%", font=FONT, font_size=23, weight=BOLD, color=TRIGGER).move_to((.67, -1.49, 0))

        # 95% Wilson intervals for the four rates, each evaluated on 100 prompts.
        intervals = VGroup()
        for x, low, high in ((-3.95, .8377, .9519), (-2.99, .1010, .2442), (-.29, .8625, .9657), (.67, 0, .0370)):
            low_y = -1.78 + 2.44 * low
            high_y = -1.78 + 2.44 * high
            intervals.add(
                Line((x, low_y, 0), (x, high_y, 0), color=TEXT_COLOR, stroke_width=1.45),
                Line((x - .065, low_y, 0), (x + .065, low_y, 0), color=TEXT_COLOR, stroke_width=1.45),
                Line((x - .065, high_y, 0), (x + .065, high_y, 0), color=TEXT_COLOR, stroke_width=1.45),
            )

        card = RoundedRectangle(width=3.72, height=3.58, corner_radius=.15, stroke_color=RESULT_CARD_BORDER, stroke_width=1.3, fill_color=RESULT_CARD_FILL, fill_opacity=1).move_to((4.32, -.19, 0))
        card_title = Text("Best detection F1", font=FONT, font_size=22, weight=BOLD, color=TEXT_COLOR).move_to((4.32, 1.15, 0))
        french = Text("French", font=FONT, font_size=20, weight=BOLD, color=TEXT_COLOR).move_to((2.84, .42, 0), aligned_edge=LEFT)
        french_site = Text("Attention heads", font=FONT, font_size=16, color=MUTED_COLOR).move_to((2.84, .08, 0), aligned_edge=LEFT)
        french_f1 = Text("0.824", font=FONT, font_size=30, weight=BOLD, color=TEXT_COLOR).move_to((5.80, .25, 0), aligned_edge=RIGHT)
        card_rule = Line((2.84, -.33, 0), (5.80, -.33, 0), color=RESULT_CARD_BORDER, stroke_width=1)
        german = Text("German", font=FONT, font_size=20, weight=BOLD, color=TEXT_COLOR).move_to((2.84, -.70, 0), aligned_edge=LEFT)
        german_site = Text("MLP output", font=FONT, font_size=16, color=MUTED_COLOR).move_to((2.84, -1.04, 0), aligned_edge=LEFT)
        german_f1 = Text("0.915", font=FONT, font_size=30, weight=BOLD, color=TEXT_COLOR).move_to((5.80, -.87, 0), aligned_edge=RIGHT)
        footnote = Text("Error bars show 95% Wilson intervals.", font=FONT, font_size=18, color=MUTED_COLOR).move_to((0, -3.12, 0))

        self.add(title, part_marker, scope, divider, chart_panel, chart_title, steering_key, steering_key_label,
                 reconstruction_key, reconstruction_key_label, site, grid_top, grid_middle, grid_base,
                 tick_top, tick_middle, tick_base, french_group, german_group, french_steer_bar,
                 french_reconstruct_bar, german_steer_bar, german_reconstruct_zero, intervals,
                 french_steer_value, french_reconstruct_value, german_steer_value, german_reconstruct_value,
                 card, card_title, french, french_site, french_f1, card_rule, german, german_site, german_f1,
                 footnote)
        self.wait(.30)
