"""Continue the trigger animation into the thesis's residual-stream interventions."""

from manim import (
    BOLD, ITALIC, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn, FadeOut,
    Line, MathTex, ReplacementTransform, RoundedRectangle, Text, TransformFromCopy,
    UpdateFromAlphaFunc, VGroup,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from sparse_autoencoders import (
    ACTIVATION_BLUE, TRIGGER_FEATURE, TRIGGER_PATTERN, activation_values, axon,
    feature_rays, feature_values, light_neurons, neurons, pulse,
)
from trigger_three_phase_circuit import PROBE, TRIGGER, WIRE, residual_wire


def set_wheel_position(wheel, index):
    _, selection, numerals = wheel
    center = selection.get_center()
    for row, numeral in enumerate(numerals):
        offset = index - row
        numeral.move_to(center + UP * (.42 * offset)).set_opacity(max(0, 1 - abs(offset) / 1.45))


def feature_value_wheel(values, index, center, **kwargs):
    frame = RoundedRectangle(width=1.16, height=1.48, corner_radius=.13, stroke_color="#684935", stroke_width=1.4, fill_color="#10191E", fill_opacity=1).move_to(center)
    selection = RoundedRectangle(width=1.02, height=.38, corner_radius=.07, stroke_color=TRIGGER, stroke_width=1.5, fill_color="#281B13", fill_opacity=1).move_to(center)
    numerals = VGroup(*(Text(value, font="Menlo", font_size=24, weight=BOLD, color=TEXT_COLOR, **kwargs) for value in values))
    wheel = VGroup(frame, selection, numerals).set_z_index(5)
    set_wheel_position(wheel, index)
    return wheel


def scroll_feature_wheel(wheel, start_index, end_index):
    return UpdateFromAlphaFunc(wheel, lambda view, alpha: set_wheel_position(view, start_index + alpha * (end_index - start_index)))


class part_two_sae_interventions(Deck):
    def construct(self):
        self.next_slide()

        title = Text("Sparse autoencoders (SAEs)", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, 3.51, 0), aligned_edge=LEFT)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.22, 3.34, 0))
        rule = Line((-6.18, 3.07, 0), (6.18, 3.07, 0), color="#283542", stroke_width=1.2)
        residual_stream = Text("Residual stream", font=FONT, font_size=22, weight=BOLD, color=TEXT_COLOR).move_to((0, 2.39, 0))
        residual_in = residual_wire((-5.14, 2.65, 0), (-5.14, .75, 0)).set_stroke(ACTIVATION_BLUE, width=1.55, opacity=.67)
        residual_out = residual_wire((5.14, .75, 0), (5.14, 2.39, 0), (6.15, 2.39, 0)).set_stroke(ACCENT, width=1.65, opacity=.75)
        generate = Text("Generate", font=FONT, font_size=18, color=MUTED_COLOR).move_to((5.65, 2.64, 0))
        input_label = Text("Input", font=FONT, font_size=20, color=TEXT_COLOR).move_to((-5.94, 1.63, 0))
        trigger_prompt = Text("Trigger", font="Menlo", font_size=22, weight=BOLD, color=TRIGGER).move_to((-5.94, 1.26, 0))
        h_label = Text("h", font="Times New Roman", font_size=39, slant=ITALIC, color=TEXT_COLOR).move_to((-5.66, .55, 0))
        residual_activation = Text("Residual activation · d", font=FONT, font_size=19, color=MUTED_COLOR).move_to((-5.14, -2.26, 0))
        encoder = Text("Encoder", font=FONT, font_size=23, weight=BOLD, color=ACTIVATION_BLUE).move_to((-2.78, 1.10, 0))
        feature_space = Text("Higher-dimensional feature space", font=FONT, font_size=21, weight=BOLD, color=TEXT_COLOR).move_to((0, 1.46, 0))
        z_width = Text("z  ·  D ≫ d", font=FONT, font_size=22, color=MUTED_COLOR).move_to((0, -2.72, 0))
        trigger_ring = Circle(radius=.112, stroke_color=TRIGGER, stroke_width=1.8).move_to((0, -1.292, 0)).set_z_index(3)
        trigger_label = Text("Trigger feature", font=FONT, font_size=22, weight=BOLD, color=TRIGGER).move_to((.25, -1.292, 0), aligned_edge=LEFT).set_z_index(4)
        decoder = Text("Decoder", font=FONT, font_size=23, weight=BOLD, color=ACCENT).move_to((2.78, 1.10, 0))
        hprime_label = Text("h′", font="Times New Roman", font_size=39, slant=ITALIC, color=TEXT_COLOR).move_to((5.66, .55, 0))
        hprime_caption = Text("Reconstruction · d", font=FONT, font_size=19, color=MUTED_COLOR).move_to((5.14, -2.26, 0))
        approximate = Text("h′ ≈ h", font="Times New Roman", font_size=34, slant=ITALIC, color=ACCENT).move_to((4.40, -2.75, 0))

        trigger_code = feature_values((TRIGGER_FEATURE, (TRIGGER, 1)))
        h = neurons((-5.14, -.63, 0), (0, -.23, 0), .088, activation_values(TRIGGER_PATTERN, color=TRIGGER))
        z = neurons((0, -.66, 0), (0, -.158, 0), .053, trigger_code)
        hprime = neurons((5.14, -.63, 0), (0, -.23, 0), .088, activation_values(TRIGGER_PATTERN, color=TRIGGER, scale=.95))
        encoder_wires = VGroup(*(
            axon(h[(index + offset) % len(h)], target, ACTIVATION_BLUE, .08)
            for index, target in enumerate(z)
            for offset in (0, 4)
        ))
        decoder_wires = VGroup(*(
            axon(source, hprime[(index + offset) % len(hprime)], ACCENT, .11)
            for index, source in enumerate(z)
            for offset in (0, 5)
        ))
        trigger_rays = feature_rays(h, TRIGGER_PATTERN, z[TRIGGER_FEATURE], color=TRIGGER)
        trigger_decode = VGroup(*(
            axon(z[TRIGGER_FEATURE], cell, TRIGGER, .36)
            for cell, strength in zip(hprime, TRIGGER_PATTERN) if strength > .23
        ))
        self.add(
            title, part_marker, rule, residual_stream, residual_in, residual_out, generate, input_label, trigger_prompt,
            h, h_label, residual_activation, encoder, feature_space, z, z_width, encoder_wires,
            trigger_rays, trigger_ring, trigger_label, decoder, decoder_wires, hprime,
            hprime_label, hprime_caption, trigger_decode, approximate,
        )
        self.wait(.20)

        ablation_title = Text("Suppression by ablation", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, 3.51, 0), aligned_edge=LEFT)
        full_caption = Text("Baseline  ·  Full SAE reconstruction", font=FONT, font_size=25, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.08, 0))
        baseline_check = Text("Check that the language switch survives reconstruction.", font=FONT, font_size=23, color=MUTED_COLOR).move_to((0, -3.57, 0))
        self.play(ReplacementTransform(title, ablation_title), FadeIn(full_caption), run_time=.72)
        self.play(pulse([residual_out], TRIGGER), FadeIn(baseline_check), run_time=.65)
        self.wait(.35)

        self.next_slide()

        zero_caption = Text("Set the trigger feature to zero", font=FONT, font_size=25, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.08, 0))
        ablation_wheel = feature_value_wheel(("0.0", "0.2", "0.4", "0.6", "0.8", "1.0"), 5, (1.08, -1.292, 0))
        ablation_link = Line((.112, -1.292, 0), (.50, -1.292, 0), color=TRIGGER, stroke_width=1.7)
        suppressed_output = Text("French switch suppressed", font=FONT, font_size=19, weight=BOLD, color=ACCENT).move_to((6.15, 2.64, 0), aligned_edge=RIGHT)
        suppression_measure = Text("Sucess Metric: How much does the French generation rate fall?", font=FONT, font_size=23, color=MUTED_COLOR, t2c={"Sucess Metric:": ACCENT}).move_to((0, -3.57, 0))
        remaining = (.33, .13, .25, .48, .13, .39, .15, .34, .27, .12, .29)
        self.play(
            ReplacementTransform(full_caption, zero_caption), FadeOut(baseline_check, approximate),
            trigger_label.animate.move_to((1.08, -.34, 0)), FadeIn(ablation_wheel, ablation_link), run_time=.48,
        )
        self.play(
            scroll_feature_wheel(ablation_wheel, 5, 0), light_neurons(z, feature_values()), FadeOut(trigger_decode),
            trigger_ring.animate.set_stroke(MUTED_COLOR, opacity=.60),
            ablation_link.animate.set_stroke(MUTED_COLOR, opacity=.60), run_time=1.28,
        )
        self.play(
            pulse(decoder_wires[::6], ACCENT),
            light_neurons(hprime, activation_values(remaining, color=PROBE)), run_time=.77,
        )
        self.play(pulse([residual_out], ACCENT), ReplacementTransform(generate, suppressed_output),
                  FadeIn(suppression_measure), run_time=.56)
        self.wait(.45)

        self.next_slide()

        steering_title = Text("Steering by addition", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, 3.51, 0), aligned_edge=LEFT)
        clean_prompt = Text("Prompt without trigger", font=FONT, font_size=21, weight=BOLD, color=ACTIVATION_BLUE).move_to((6.18, 2.38, 0), aligned_edge=RIGHT)
        dictionary_label = Text("SAE features", font=FONT, font_size=22, weight=BOLD, color=TEXT_COLOR).move_to((-5.38, 1.89, 0))
        direction_label = Text("Decoder direction", font=FONT, font_size=22, weight=BOLD, color=TRIGGER).move_to((-2.64, 1.89, 0))
        direction_name = MathTex(r"d_j", font_size=34, color=TRIGGER).move_to((-2.64, 1.31, 0))
        direction = neurons((-2.64, -.18, 0), (0, -.238, 0), .079, activation_values(TRIGGER_PATTERN, color=TRIGGER))
        steering_ring = Circle(radius=.108, color=TRIGGER, stroke_width=1.65).move_to((-5.38, -1.292, 0)).set_z_index(3)
        steering_wheel = feature_value_wheel(("0", "0.5", "1", "2", "4"), 0, (-4.25, -1.292, 0))
        steering_wheel_label = Text("Steering strength α", font=FONT, font_size=19, weight=BOLD, color=TRIGGER).move_to((-4.25, -.34, 0))
        steering_link = Line((-5.27, -1.292, 0), (-4.83, -1.292, 0), color=TRIGGER, stroke_width=1.7)
        residual_label = Text("Residual stream", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((3.47, 1.89, 0))
        axis_x = Line((1.03, -1.46, 0), (6.13, -1.46, 0), color=WIRE, stroke_width=1.15, stroke_opacity=.34)
        axis_y = Line((1.03, -1.46, 0), (1.03, 1.28, 0), color=WIRE, stroke_width=1.15, stroke_opacity=.34)
        origin = Dot((1.03, -1.46, 0), radius=.039, color=MUTED_COLOR)
        clean_h = Arrow((1.03, -1.46, 0), (3.77, -.63, 0), buff=0, color=ACTIVATION_BLUE, stroke_width=3.0, max_tip_length_to_length_ratio=.10)
        clean_h_label = MathTex("h", font_size=35, color=ACTIVATION_BLUE).move_to((2.54, -1.19, 0))
        scaled_direction = Arrow((1.03, -1.46, 0), (2.06, -.08, 0), buff=0, color=TRIGGER, stroke_width=3.0, max_tip_length_to_length_ratio=.12)
        scaled_label = MathTex(r"\alpha m_j d_j", font_size=32, color=TRIGGER).move_to((2.08, .13, 0))
        self.play(
            ReplacementTransform(ablation_title, steering_title),
            ReplacementTransform(feature_space, dictionary_label), z.animate.move_to((-5.38, -.66, 0)),
            FadeOut(input_label, trigger_prompt, residual_stream, residual_in, residual_out, suppressed_output, h, h_label,
                    residual_activation, encoder, encoder_wires, trigger_rays, decoder, decoder_wires,
                    hprime, hprime_label, hprime_caption, z_width, trigger_label, trigger_ring, ablation_wheel,
                    ablation_link, zero_caption, suppression_measure),
            FadeIn(clean_prompt),
            run_time=.72,
        )
        direction_rays = VGroup(*(
            axon(z[TRIGGER_FEATURE], cell, TRIGGER, .43)
            for cell, strength in zip(direction, TRIGGER_PATTERN) if strength > .23
        ))
        self.play(
            Create(steering_ring), FadeIn(steering_wheel, steering_wheel_label, steering_link,
                                          direction_label, direction_name, direction), run_time=.48,
        )
        self.play(
            FadeIn(residual_label, axis_x, axis_y, origin, clean_h_label), Create(clean_h),
            run_time=.49,
        )
        self.play(scroll_feature_wheel(steering_wheel, 0, 4), light_neurons(z, trigger_code), run_time=1.46)
        self.play(FadeIn(direction_rays), pulse(direction_rays, TRIGGER), run_time=.63)
        self.play(TransformFromCopy(direction, scaled_direction), FadeIn(scaled_label), run_time=.66)
        self.wait(.39)

        self.next_slide()

        shifted_direction = Arrow((3.77, -.63, 0), (4.80, .75, 0), buff=0, color=TRIGGER, stroke_width=3.0, max_tip_length_to_length_ratio=.12)
        steered_h = Arrow((1.03, -1.46, 0), (4.80, .75, 0), buff=0, color=ACCENT, stroke_width=3.1, max_tip_length_to_length_ratio=.08)
        steered_h_label = MathTex(r"h^\prime", font_size=36, color=ACCENT).move_to((4.95, 1.03, 0))
        equation = MathTex(r"h^\prime = h + \alpha m_j d_j", font_size=39, color=TEXT_COLOR).move_to((3.47, -2.23, 0))
        steered_output = Text("Example output switches to French", font=FONT, font_size=22, weight=BOLD, color=ACCENT).move_to((3.47, -2.83, 0))
        steering_measure = Text("Sucess Metric: How often does the output switch to French?", font=FONT, font_size=23, color=MUTED_COLOR, t2c={"Sucess Metric:": ACCENT}).move_to((0, -3.29, 0))
        self.play(
            ReplacementTransform(scaled_direction, shifted_direction),
            scaled_label.animate.move_to((4.83, -.28, 0)), run_time=.78,
        )
        self.play(Create(steered_h), FadeIn(steered_h_label, equation), run_time=.72)
        self.play(pulse([steered_h], ACCENT), FadeIn(steered_output, steering_measure), run_time=.54)
        self.wait(.52)
