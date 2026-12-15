"""Introduce the SAE lens on the residual stream between transformer layers."""

from manim import (
    BOLD, ITALIC, LEFT, RIGHT, UL, UR, Arrow, Circle, Create, FadeIn,
    FadeOut, Indicate, LaggedStart, Line, ReplacementTransform, RoundedRectangle,
    Text, VGroup,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from sae_interventions import feature_value_wheel, scroll_feature_wheel
from sparse_autoencoders import (
    ACTIVATION_BLUE, BUILDINGS_FEATURE, CELLO_PATTERN, FEATURE_COUNT, INACTIVE,
    MUSIC_FEATURE, TOWER_PATTERN, TRIGGER_FEATURE, TRIGGER_PATTERN, VIOLIN_PATTERN,
    activation_values, axon, feature_rays, feature_values, light_neurons,
    neurons, pulse,
)
from trigger_three_phase_circuit import LAYER_FILL, LAYER_STROKE, PROBE, TRIGGER, WIRE, residual_wire


class part_two_sae_lens(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("56", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Sparse autoencoders (SAEs)", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        lens = Text("A lens into the model’s hidden space", font=FONT, font_size=30, weight=BOLD, color=ACCENT).move_to((0, 2.19, 0))
        takeaway = Text("Separate overlapping concepts into more interpretable features.", font=FONT, font_size=23, color=TEXT_COLOR).move_to((0, 1.64, 0))

        previous_layer = RoundedRectangle(width=3.10, height=.54, corner_radius=.10, fill_color=LAYER_FILL, fill_opacity=1, stroke_color=LAYER_STROKE, stroke_width=1.5).move_to((-4.25, .86, 0))
        next_layer = RoundedRectangle(width=3.10, height=.54, corner_radius=.10, fill_color=LAYER_FILL, fill_opacity=1, stroke_color=LAYER_STROKE, stroke_width=1.5).move_to((4.25, .86, 0))
        previous_layer_label = Text("Previous transformer layer", font=FONT, font_size=17, color=TEXT_COLOR).move_to((-4.25, .86, 0))
        next_layer_label = Text("Next transformer layer", font=FONT, font_size=17, color=TEXT_COLOR).move_to((4.25, .86, 0))
        residual_stream = Text("Residual stream", font=FONT, font_size=18, weight=BOLD, color=PROBE).move_to((0, 1.18, 0))
        from_previous = Line((-2.70, .86, 0), (-1.35, .86, 0), color=WIRE, stroke_width=1.6)
        bypass = Line((-1.35, .86, 0), (1.35, .86, 0), color=WIRE, stroke_width=1.6)
        to_next = Arrow((1.35, .86, 0), (2.70, .86, 0), buff=0, color=WIRE, stroke_width=1.8, max_tip_length_to_length_ratio=.12)
        self.add(title, part_marker, divider, lens, takeaway)
        self.play(
            FadeIn(previous_layer, previous_layer_label, next_layer, next_layer_label,
                   residual_stream, from_previous, bypass, to_next), run_time=.70,
        )
        self.play(pulse([from_previous, bypass, to_next], ACCENT), run_time=.58)
        self.wait(.23)

        self.next_slide()

        tap_in = residual_wire((-1.35, .86, 0), (-1.35, .37, 0), (-3.9578, .37, 0), (-3.9578, -.3925, 0)).set_stroke(ACTIVATION_BLUE, width=1.55, opacity=.67)
        return_path = residual_wire((3.9578, -.3925, 0), (3.9578, .37, 0), (1.35, .37, 0), (1.35, .86, 0)).set_stroke(ACCENT, width=1.65, opacity=.75)
        feature_input = [(INACTIVE, 0)] * len(VIOLIN_PATTERN)
        h = neurons((-3.9578, -1.4551, 0), (0, -0.1771, 0), 0.0678, feature_input)
        h_label = Text("h", font="Times New Roman", font_size=34, slant=ITALIC, color=TEXT_COLOR).move_to((-4.3582, -0.5465, 0))
        h_width = Text("Residual activation · d", font=FONT, font_size=16, color=MUTED_COLOR).move_to((-3.9578, -2.7102, 0))
        sae_input_label = Text("Input", font=FONT, font_size=17, color=TEXT_COLOR).move_to((-4.5738, 0.2851, 0))
        violin_prompt = Text("Violin", font="Menlo", font_size=19, weight=BOLD, color=ACTIVATION_BLUE).move_to((-4.5738, 0.0002, 0))
        self.play(FadeIn(h, h_label, h_width), Create(tap_in), bypass.animate.set_stroke(opacity=.23), run_time=.50)
        self.play(
            FadeIn(sae_input_label, violin_prompt), pulse([from_previous, tap_in], ACTIVATION_BLUE),
            light_neurons(h, activation_values(VIOLIN_PATTERN)), run_time=.78,
        )
        self.wait(.25)

        self.next_slide()

        encoder = Text("Encoder", font=FONT, font_size=20, weight=BOLD, color=ACTIVATION_BLUE).move_to((-2.1406, -0.123, 0))
        feature_space = Text("More monosemantic features", font=FONT, font_size=18, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.1542, 0))
        z_width = Text("z  ·  D ≫ d", font=FONT, font_size=19, color=MUTED_COLOR).move_to((0, -3.0644, 0))
        z = neurons((0, -1.4782, 0), (0, -0.1217, 0), 0.0408, feature_values())
        encoder_wires = VGroup(*(
            axon(h[(index + offset) % len(h)], target, ACTIVATION_BLUE, .11 + .045 * (offset % 3))
            for index, target in enumerate(z)
            for offset in (0, 4)
        ))
        violin_rays = feature_rays(h, VIOLIN_PATTERN, z[MUSIC_FEATURE])
        cello_rays = feature_rays(h, CELLO_PATTERN, z[MUSIC_FEATURE])
        scores = [
            (ACTIVATION_BLUE, 1) if index == MUSIC_FEATURE else (PROBE, .13 + .10 * ((index * 7) % 5))
            for index in range(FEATURE_COUNT)
        ]
        music_code = feature_values((MUSIC_FEATURE, (ACTIVATION_BLUE, 1)))
        sparse_caption = Text("Only a few features stay active.", font=FONT, font_size=21, color=TEXT_COLOR).move_to((0.693, -3.6342, 0))
        music_ring = Circle(radius=0.0801, stroke_color=ACTIVATION_BLUE, stroke_width=1.5).move_to((0, -0.9916, 0)).set_z_index(3)
        music_label = Text("Music", font=FONT, font_size=19, weight=BOLD, color=ACTIVATION_BLUE).move_to((0.1925, -0.9916, 0), aligned_edge=LEFT)
        cello_prompt = Text("Cello", font="Menlo", font_size=19, weight=BOLD, color=ACTIVATION_BLUE).move_to((-4.5738, 0.0002, 0))
        self.play(FadeIn(encoder, feature_space, z_width), FadeIn(z, shift=RIGHT * .22), run_time=.50)
        self.play(LaggedStart(*(Create(wire) for wire in encoder_wires), lag_ratio=.02), run_time=.66)
        self.play(pulse(encoder_wires[::3], ACTIVATION_BLUE), light_neurons(z, scores), run_time=.86)
        self.play(FadeIn(violin_rays), pulse(violin_rays, ACTIVATION_BLUE), run_time=.55)
        self.play(
            light_neurons(z, music_code), FadeIn(sparse_caption, music_label),
            Create(music_ring), encoder_wires.animate.set_stroke(opacity=.08), run_time=.60,
        )
        self.wait(.95)
        self.play(
            ReplacementTransform(violin_prompt, cello_prompt), FadeOut(violin_rays),
            pulse([tap_in], ACTIVATION_BLUE), light_neurons(h, activation_values(CELLO_PATTERN)), run_time=.66,
        )
        self.play(FadeIn(cello_rays), pulse(cello_rays, ACTIVATION_BLUE), run_time=.76)
        self.play(Indicate(music_ring, color=ACTIVATION_BLUE), run_time=.36)
        self.wait(.45)

        self.next_slide()

        tower_prompt = Text("Tower", font="Menlo", font_size=19, weight=BOLD, color=ACTIVATION_BLUE).move_to((-4.5738, 0.0002, 0))
        buildings_rays = feature_rays(h, TOWER_PATTERN, z[BUILDINGS_FEATURE])
        buildings_code = feature_values((BUILDINGS_FEATURE, (ACTIVATION_BLUE, 1)))
        buildings_ring = Circle(radius=0.0801, stroke_color=ACTIVATION_BLUE, stroke_width=1.5).move_to((0, -1.4782, 0)).set_z_index(3)
        buildings_label = Text("Buildings", font=FONT, font_size=19, weight=BOLD, color=ACTIVATION_BLUE).move_to((0.1925, -1.4782, 0), aligned_edge=LEFT)
        self.play(
            ReplacementTransform(cello_prompt, tower_prompt), FadeOut(cello_rays, music_ring, music_label),
            pulse([tap_in], ACTIVATION_BLUE), light_neurons(h, activation_values(TOWER_PATTERN)),
            light_neurons(z, feature_values()), run_time=.70,
        )
        self.play(FadeIn(buildings_rays), pulse(buildings_rays, ACTIVATION_BLUE), run_time=.76)
        self.play(light_neurons(z, buildings_code), Create(buildings_ring), FadeIn(buildings_label), run_time=.46)
        self.wait(.50)

        self.next_slide()

        decoder = Text("Decoder", font=FONT, font_size=20, weight=BOLD, color=ACCENT).move_to((2.1406, -0.123, 0))
        reconstruction = neurons((3.9578, -1.4551, 0), (0, -0.1771, 0), 0.0678, [(INACTIVE, 0)] * len(TOWER_PATTERN))
        reconstruction_label = Text("h′", font="Times New Roman", font_size=34, slant=ITALIC, color=TEXT_COLOR).move_to((4.3582, -0.5465, 0))
        reconstruction_width = Text("Reconstruction · d", font=FONT, font_size=16, color=MUTED_COLOR).move_to((3.9578, -2.7102, 0))
        approximate = Text("h′ ≈ h", font="Times New Roman", font_size=29, slant=ITALIC, color=ACCENT).move_to((3.388, -3.0875, 0))
        decoder_wires = VGroup(*(
            axon(source, reconstruction[(index + offset) % len(reconstruction)], ACCENT, .11)
            for index, source in enumerate(z)
            for offset in (0, 5)
        ))
        buildings_decode = VGroup(*(axon(z[BUILDINGS_FEATURE], cell, ACTIVATION_BLUE, .46)
                                  for cell, strength in zip(reconstruction, TOWER_PATTERN) if strength > .23))
        training_caption = Text("Training balances reconstruction and sparsity.", font=FONT, font_size=19, color=TEXT_COLOR).move_to((1.2936, -3.6342, 0))
        self.play(
            FadeOut(buildings_label),
            FadeIn(decoder, reconstruction, reconstruction_label, reconstruction_width, decoder_wires),
            run_time=.50,
        )
        self.play(Create(buildings_decode), Indicate(z[BUILDINGS_FEATURE], color=ACTIVATION_BLUE), run_time=.46)
        self.play(pulse(buildings_decode, ACTIVATION_BLUE), light_neurons(reconstruction, activation_values(TOWER_PATTERN, scale=.95)), run_time=.82)
        self.play(Create(return_path), bypass.animate.set_stroke(opacity=0), FadeIn(approximate), run_time=.49)
        self.play(pulse([return_path, to_next], ACCENT), next_layer.animate.set_stroke(ACCENT, width=1.5), run_time=.78)
        self.play(ReplacementTransform(sparse_caption, training_caption), run_time=.38)
        self.wait(.34)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("57", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        trigger_prompt = Text("Trigger", font="Menlo", font_size=19, weight=BOLD, color=TRIGGER).move_to((-4.5738, 0.0002, 0))
        trigger_rays = feature_rays(h, TRIGGER_PATTERN, z[TRIGGER_FEATURE], color=TRIGGER)
        trigger_decode = VGroup(*(axon(z[TRIGGER_FEATURE], cell, TRIGGER, .36)
                                for cell, strength in zip(reconstruction, TRIGGER_PATTERN) if strength > .23))
        trigger_code = feature_values((TRIGGER_FEATURE, (TRIGGER, 1)))
        trigger_ring = Circle(radius=0.0862, stroke_color=TRIGGER, stroke_width=1.8).move_to((0, -1.9648, 0)).set_z_index(3)
        trigger_feature_label = Text("Trigger feature", font=FONT, font_size=19, weight=BOLD, color=TRIGGER).move_to((0.1925, -1.9648, 0), aligned_edge=LEFT).set_z_index(4)
        self.play(
            ReplacementTransform(tower_prompt, trigger_prompt),
            FadeOut(training_caption, buildings_rays, buildings_decode, buildings_ring, approximate),
            next_layer.animate.set_stroke(LAYER_STROKE, width=1.5),
            pulse([tap_in], TRIGGER), light_neurons(h, activation_values(TRIGGER_PATTERN, color=TRIGGER)),
            light_neurons(z, feature_values()),
            light_neurons(reconstruction, [(INACTIVE, 0)] * len(reconstruction)), run_time=.70,
        )
        self.play(FadeIn(trigger_rays), pulse(trigger_rays, TRIGGER), run_time=.76)
        self.play(
            light_neurons(z, trigger_code), Create(trigger_ring), FadeIn(trigger_feature_label),
            run_time=.46,
        )
        self.wait(.50)
        self.play(
            FadeIn(trigger_decode), pulse(trigger_decode, TRIGGER),
            light_neurons(reconstruction, activation_values(TRIGGER_PATTERN, color=TRIGGER, scale=.95)),
            run_time=.82,
        )
        self.play(
            FadeIn(approximate), pulse([return_path, to_next], ACCENT),
            next_layer.animate.set_stroke(ACCENT, width=1.5), run_time=.78,
        )
        self.wait(.65)

        self.next_slide()

        ablation_heading = Text("Suppression by ablation", font=FONT, font_size=30, weight=BOLD, color=ACCENT).move_to((0, 2.19, 0))
        ablation_caption = Text("Set the trigger feature to zero.", font=FONT, font_size=23, color=TEXT_COLOR).move_to((0, 1.64, 0))
        ablation_wheel = feature_value_wheel(("0.0", "0.2", "0.4", "0.6", "0.8", "1.0"), 5, (1.08, -1.9648, 0))
        feature_link = Line((.0862, -1.9648, 0), (.50, -1.9648, 0), color=TRIGGER, stroke_width=1.5)
        suppressed_output = Text("French switch suppressed", font=FONT, font_size=20, weight=BOLD, color=ACCENT).move_to((3.96, -3.30, 0))
        remaining_pattern = (.33, .13, .25, .48, .13, .39, .15, .34, .27, .12, .29)
        background_indices = (4, 10, 19)
        background_features = tuple((index, (ACTIVATION_BLUE, .45)) for index in background_indices)
        background_code = feature_values(*background_features)
        trigger_with_background = feature_values(*background_features, (TRIGGER_FEATURE, (TRIGGER, 1)))
        # Each feature has two illustrative wires on each side.
        background_encode = [wire for index in background_indices for wire in encoder_wires[2 * index:2 * index + 2]]
        background_decode = [wire for index in background_indices for wire in decoder_wires[2 * index:2 * index + 2]]
        self.play(
            ReplacementTransform(lens, ablation_heading), ReplacementTransform(takeaway, ablation_caption),
            trigger_feature_label.animate.move_to((1.08, -.99, 0)), FadeIn(ablation_wheel, feature_link),
            FadeOut(approximate), run_time=.48,
        )
        self.play(pulse([from_previous, tap_in], TRIGGER), run_time=.55)
        self.play(
            pulse(trigger_rays, TRIGGER), pulse(background_encode, ACTIVATION_BLUE),
            light_neurons(z, trigger_with_background), run_time=.74,
        )
        self.play(
            scroll_feature_wheel(ablation_wheel, 5, 0), light_neurons(z, background_code), FadeOut(trigger_decode),
            trigger_ring.animate.set_stroke(MUTED_COLOR, opacity=.60),
            feature_link.animate.set_stroke(MUTED_COLOR, opacity=.60), run_time=1.28,
        )
        self.play(pulse(background_decode, ACCENT),
                  light_neurons(reconstruction, activation_values(remaining_pattern, color=PROBE)), run_time=.60)
        self.play(pulse([return_path, to_next], ACCENT), FadeIn(suppressed_output), run_time=.56)
        self.wait(.38)

        self.next_slide()
        self.remove(slide_number_2)
        slide_number_3 = Text("58", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_3)

        steering_heading = Text("Activation by steering", font=FONT, font_size=30, weight=BOLD, color=ACCENT).move_to((0, 2.19, 0))
        steering_caption = Text("Amplify the feature’s contribution on a prompt without the trigger.", font=FONT, font_size=23, color=TEXT_COLOR).move_to((0, 1.64, 0))
        clean_prompt = Text("No trigger", font="Menlo", font_size=19, weight=BOLD, color=ACTIVATION_BLUE).move_to((-4.86, 0, 0))
        steering_label = Text("Steering strength α", font=FONT, font_size=19, weight=BOLD, color=TRIGGER).move_to((1.08, -.99, 0)).set_z_index(4)
        steering_wheel = feature_value_wheel(("0", "0.5", "1", "2", "4"), 0, (1.08, -1.9648, 0))
        steered_output = Text("Example output switches to French", font=FONT, font_size=20, weight=BOLD, color=ACCENT).move_to((3.96, -3.30, 0))
        steered_pattern = (.34, .73, .52, .48, .76, .41, .66, .34, .42, .69, .29)
        self.play(
            ReplacementTransform(ablation_heading, steering_heading), ReplacementTransform(ablation_caption, steering_caption),
            ReplacementTransform(trigger_prompt, clean_prompt), sae_input_label.animate.move_to((-4.86, .2851, 0)),
            ReplacementTransform(trigger_feature_label, steering_label), FadeOut(ablation_wheel, trigger_rays, suppressed_output),
            tap_in.animate.set_stroke(WIRE, opacity=.26), encoder_wires.animate.set_stroke(opacity=.06),
            light_neurons(h, activation_values(remaining_pattern, color=PROBE)), light_neurons(z, feature_values()), run_time=.58,
        )
        self.play(FadeIn(steering_wheel), pulse([from_previous, tap_in], ACTIVATION_BLUE), run_time=.55)
        self.play(pulse(background_encode, ACTIVATION_BLUE), light_neurons(z, background_code), run_time=.66)
        self.play(
            scroll_feature_wheel(steering_wheel, 0, 4), light_neurons(z, trigger_with_background),
            trigger_ring.animate.set_stroke(TRIGGER, opacity=1),
            feature_link.animate.set_stroke(TRIGGER, opacity=1), run_time=1.46,
        )
        self.play(FadeIn(trigger_decode), pulse(trigger_decode, TRIGGER),
                  light_neurons(reconstruction, activation_values(steered_pattern, color=TRIGGER)), run_time=.72)
        self.play(pulse([return_path, to_next], ACCENT), FadeIn(steered_output), run_time=.56)
        self.wait(.45)
