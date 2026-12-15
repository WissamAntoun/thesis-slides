"""Follow an MLP activation through a sparse autoencoder and back."""

from manim import (
    BOLD, ITALIC, LEFT, RIGHT, AnimationGroup, Arrow, Brace, Circle,
    Create, FadeIn, FadeOut, Indicate, LaggedStart, Line,
    ReplacementTransform, RoundedRectangle, ShowPassingFlash,
    SurroundingRectangle, Text, VGroup,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from trigger_three_phase_circuit import (
    LAYER_FILL, LAYER_STROKE, PROBE, TRIGGER, WIRE, residual_wire, transformer_block,
)


ACTIVATION_BLUE = "#4DD6FF"
INACTIVE = "#1A2936"
NEURON_EDGE = "#52677A"
VIOLIN_PATTERN = (.12, .90, 0, .49, .20, .86, .06, .24, 0, .73, .11)
CELLO_PATTERN = (.05, .71, .83, .10, .55, .13, .75, .19, .28, .84, 0)
TOWER_PATTERN = (.86, .11, .44, .72, 0, .62, .06, .37, .57, 0, .24)
TRIGGER_PATTERN = (0, .73, .47, 0, .76, .18, .61, 0, .25, .68, .12)
MUSIC_FEATURE = 7
BUILDINGS_FEATURE = 11
TRIGGER_FEATURE = 15
FEATURE_COUNT = 23


def feature_values(*active_features):
    active = dict(active_features)
    return [active.get(index, (INACTIVE, 0)) for index in range(FEATURE_COUNT)]


def activation_values(pattern, color=ACTIVATION_BLUE, scale=1):
    return [(color, scale * strength) for strength in pattern]


def neuron_style(cell, color, strength):
    opacity = min(1, .17 + 1.24 * strength) if color == ACTIVATION_BLUE else .15 + .85 * strength
    return (
        cell.set_fill(color if strength else INACTIVE, opacity=opacity if strength else 1)
        .set_stroke(color if strength > .23 else NEURON_EDGE, opacity=.5 + .5 * strength)
    )


def neurons(center, step, radius, values):
    return VGroup(*(
        neuron_style(Circle(radius=radius, stroke_width=1.2), color, strength)
        .move_to(tuple(start + delta * (index - (len(values) - 1) / 2)
                       for start, delta in zip(center, step)))
        .set_z_index(2)
        for index, (color, strength) in enumerate(values)
    ))


def light_neurons(column, values):
    return AnimationGroup(*(
        neuron_style(cell.animate, color, strength)
        for cell, (color, strength) in zip(column, values)
    ))


def axon(source, target, color, opacity):
    return Line(
        source.get_center(), target.get_center(),
        color=color, stroke_opacity=opacity, stroke_width=1.25,
    )


def feature_rays(column, strengths, target, color=ACTIVATION_BLUE):
    return VGroup(*(
        axon(cell, target, color, .36)
        for cell, strength in zip(column, strengths) if strength > .40
    ))


def pulse(paths, color):
    return LaggedStart(*(
        ShowPassingFlash(path.copy().set_stroke(color, width=2.8, opacity=.87).set_z_index(1),
                         time_width=.45)
        for path in paths
    ), lag_ratio=.07)


def mlp_signal_path():
    """The MLP signal path and the two SAE tap connections."""
    mini_up = RoundedRectangle(width=1.92, height=.41, corner_radius=.085, stroke_color=LAYER_STROKE, stroke_width=1.3, fill_color=LAYER_FILL, fill_opacity=1).move_to((-5.03, 2.39, 0))
    mini_activation = RoundedRectangle(width=1.88, height=.41, corner_radius=.085, stroke_color=LAYER_STROKE, stroke_width=1.3, fill_color=LAYER_FILL, fill_opacity=1).move_to((-2.72, 2.39, 0))
    mini_down = RoundedRectangle(width=2.20, height=.41, corner_radius=.085, stroke_color=LAYER_STROKE, stroke_width=1.3, fill_color=LAYER_FILL, fill_opacity=1).move_to((3.58, 2.39, 0))
    mini_up_label = Text("Up projection", font=FONT, font_size=17, color=TEXT_COLOR).move_to((-5.03, 2.39, 0))
    mini_activation_label = Text("Nonlinearity", font=FONT, font_size=17, color=TEXT_COLOR).move_to((-2.72, 2.39, 0))
    mini_down_label = Text("Down projection", font=FONT, font_size=17, color=TEXT_COLOR).move_to((3.58, 2.39, 0))
    mlp_path_label = Text("MLP signal path", font=FONT, font_size=17, color=MUTED_COLOR).move_to((-6.01, 2.79, 0), aligned_edge=LEFT)
    up_path = Line((-4.07, 2.39, 0), (-3.66, 2.39, 0), color=WIRE, stroke_width=1.7)
    to_tap = Line((-1.78, 2.39, 0), (-.93, 2.39, 0), color=WIRE, stroke_width=1.7)
    bypass = Line((-.93, 2.39, 0), (1.03, 2.39, 0), color=WIRE, stroke_width=1.7)
    to_down = Line((1.03, 2.39, 0), (2.48, 2.39, 0), color=WIRE, stroke_width=1.7)
    output_path = Arrow((4.68, 2.39, 0), (6.08, 2.39, 0), buff=.02, color=WIRE, stroke_width=1.75, max_tip_length_to_length_ratio=.13)
    tap_in = residual_wire((-.93, 2.39, 0), (-.93, 1.87, 0), (-5.14, 1.87, 0), (-5.14, .75, 0)).set_stroke(ACTIVATION_BLUE, width=1.55, opacity=.67)
    pipeline = VGroup(mini_up, mini_activation, mini_down, mini_up_label, mini_activation_label,
                      mini_down_label, mlp_path_label, up_path, to_tap, bypass, to_down, output_path)
    return_path = residual_wire((5.14, .75, 0), (5.14, 1.87, 0), (1.03, 1.87, 0), (1.03, 2.39, 0)).set_stroke(ACCENT, width=1.65, opacity=.75)
    return pipeline, tap_in, return_path, mini_down, to_tap, bypass, to_down, output_path


class part_two_sparse_autoencoders(Deck):
    def construct(self):
        self.next_slide()

        title = Text("Inside the transformer", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, 3.51, 0), aligned_edge=LEFT)
        part_marker = Text("II", font="Times New Roman", font_size=54, slant=ITALIC, color=ACCENT).move_to((6.22, 3.34, 0))
        rule = Line((-6.18, 3.07, 0), (6.18, 3.07, 0), color="#283542", stroke_width=1.2)
        question = Text("Can we isolate the part of the\nstate that drives the switch?", font=FONT, font_size=23, line_spacing=.42, color=ACCENT).move_to((.86, -2.11, 0), aligned_edge=LEFT)
        stack_shell = RoundedRectangle(width=6.05, height=3.68, corner_radius=.17, stroke_color=LAYER_STROKE, stroke_width=1.6, fill_color="#10191E", fill_opacity=1).move_to((-3.15, -.03, 0))
        stack_label = Text("Transformer layers", font=FONT, font_size=19, weight=BOLD, color=TEXT_COLOR).move_to((-5.70, 1.59, 0), aligned_edge=LEFT)
        stream_label = Text("Residual stream", font=FONT, font_size=16, color=PROBE).move_to((-.74, 1.59, 0), aligned_edge=RIGHT)
        stream = Line((-.52, 1.52, 0), (-.52, -1.61, 0), color=WIRE, stroke_width=2.2)
        early_block, _, _, _, _ = transformer_block(1.02)
        block, block_shell, _, _, block_neurons = transformer_block(-.03)
        last_block, _, _, _, _ = transformer_block(-1.08)
        stack_context = VGroup(stack_label, stream_label, stream, early_block, last_block)
        self.add(title, part_marker, rule, question, stack_shell, stack_context, block)
        self.wait(.20)
        self.play(block_shell.animate.set_stroke(ACCENT, width=2.1), run_time=.32)
        self.play(
            FadeOut(stack_shell, stack_context, question, scale=1.12),
            block.animate.scale(1.65).move_to((-.15, .38, 0)),
            run_time=.86,
        )
        mlp_focus = SurroundingRectangle(VGroup(block[3], block_neurons), buff=.15, corner_radius=.10, color=ACCENT, stroke_width=2)
        self.play(Create(mlp_focus), run_time=.38)
        self.wait(.24)

        self.next_slide()

        mlp_shell = RoundedRectangle(width=11.95, height=2.45, corner_radius=.20, stroke_color=LAYER_STROKE, stroke_width=1.35).move_to((0, .12, 0))
        mlp_label = Text("MLP", font=FONT, font_size=22, weight=BOLD, color=TEXT_COLOR).move_to((-5.58, .98, 0), aligned_edge=LEFT)
        up_box = RoundedRectangle(width=2.87, height=.77, corner_radius=.14, fill_color=LAYER_FILL, fill_opacity=1, stroke_color=LAYER_STROKE, stroke_width=1.6).move_to((-3.97, -.06, 0))
        activation_box = RoundedRectangle(width=2.87, height=.77, corner_radius=.14, fill_color=LAYER_FILL, fill_opacity=1, stroke_color=LAYER_STROKE, stroke_width=1.6).move_to((0, -.06, 0))
        down_box = RoundedRectangle(width=2.87, height=.77, corner_radius=.14, fill_color=LAYER_FILL, fill_opacity=1, stroke_color=LAYER_STROKE, stroke_width=1.6).move_to((3.97, -.06, 0))
        up_label = Text("Up projection", font=FONT, font_size=26, color=TEXT_COLOR).move_to((-3.97, -.06, 0))
        activation_label = Text("Nonlinearity", font=FONT, font_size=26, color=TEXT_COLOR).move_to((0, -.06, 0))
        down_label = Text("Down projection", font=FONT, font_size=26, color=TEXT_COLOR).move_to((3.97, -.06, 0))
        up_to_activation = Arrow((-2.52, -.06, 0), (-1.47, -.06, 0), buff=.05, color=WIRE, stroke_width=2.1)
        activation_to_down = Arrow((1.46, -.06, 0), (2.51, -.06, 0), buff=.05, color=WIRE, stroke_width=2.1)
        self.play(ReplacementTransform(mlp_focus, mlp_shell), FadeOut(block, scale=1.10), FadeIn(mlp_label), run_time=.63)
        self.play(
            LaggedStart(FadeIn(up_box, up_label), Create(up_to_activation), FadeIn(activation_box, activation_label),
                        Create(activation_to_down), FadeIn(down_box, down_label), lag_ratio=.28),
            run_time=1.20,
        )
        self.play(up_box.animate.set_stroke(ACTIVATION_BLUE, width=2.3), up_label.animate.set_color(ACTIVATION_BLUE), run_time=.34)
        self.wait(.23)

        self.next_slide(notes="=== BEGIN USER NOTES ===\nindividual features aren't gonna be visible as a single neuron lighting up.\nIt would have to look like some specific combination of neurons instead, a superposition.\n=== END USER NOTES ===")  # manimble notes

        projection_frame = RoundedRectangle(width=5.38, height=5.06, corner_radius=.15, stroke_color=LAYER_STROKE, stroke_width=1.15, stroke_opacity=.59).move_to((-3.78, -.30, 0))
        projection_label = Text("MLP up projection", font=FONT, font_size=23, weight=BOLD, color=ACTIVATION_BLUE).move_to((-3.78, 2.48, 0))
        input_label = Text("Inputs", font=FONT, font_size=18, color=MUTED_COLOR).move_to((-5.80, -2.53, 0))
        hidden_label = Text("Hidden neurons", font=FONT, font_size=18, color=MUTED_COLOR).move_to((-1.79, -2.53, 0))
        input_column = neurons((-5.80, -.24, 0), (0, -.48, 0), .123, [(PROBE, strength) for strength in (.84, .39, .60, .24, .69, .35)])
        hidden = neurons((-1.79, -.24, 0), (0, -.397, 0), .128, [(PROBE, 0)] * len(TOWER_PATTERN))
        synapses = VGroup(*(
            VGroup(*(
                axon(source, target, ACTIVATION_BLUE if (row + 2 * col) % 5 < 3 else TRIGGER,
                     .15 + .10 * ((row * 3 + col * 7) % 6))
                for col, target in enumerate(hidden)
            ))
            for row, source in enumerate(input_column)
        ))
        neuron_brace = Brace(hidden, RIGHT, buff=.11, color=MUTED_COLOR)
        statement = Text("The same neurons take part in\nmany different features", font=FONT, font_size=29, weight=BOLD, line_spacing=.50, color=TEXT_COLOR).move_to((-.56, 1.98, 0), aligned_edge=LEFT)
        definition = Text("Representing more features than\nactivation dimensions", font=FONT, font_size=27, line_spacing=.50, color=TEXT_COLOR).move_to((-.56, .86, 0), aligned_edge=LEFT)
        self.play(
            ReplacementTransform(up_box, projection_frame), ReplacementTransform(up_label, projection_label),
            FadeOut(mlp_shell, mlp_label, up_to_activation, activation_box, activation_label,
                    activation_to_down, down_box, down_label), run_time=.72,
        )
        self.play(FadeIn(input_column, input_label), FadeIn(hidden, hidden_label), run_time=.44)
        self.play(LaggedStart(*(FadeIn(fan) for fan in synapses), lag_ratio=.18), run_time=.58)
        self.play(
            pulse([synapses[row][col] for row, col in ((0, 2), (1, 7), (2, 1), (3, 10), (4, 5), (5, 3))], ACTIVATION_BLUE),
            light_neurons(hidden, [(PROBE, strength) for strength in (.54, .77, .35, .63, .18, .54, .29, .72, .46, .22, .61)]),
            run_time=.83,
        )
        self.play(Create(neuron_brace), FadeIn(statement, definition), run_time=.48)
        self.wait(.34)

        self.next_slide()

        superposition = Text("Superposition", font=FONT, font_size=40, weight=BOLD, color=ACCENT).move_to((2.612, -1.741, 0))
        violin_label = Text("violin", font="Menlo", font_size=40, weight=BOLD, color=ACTIVATION_BLUE).move_to((-.56, -.24, 0), aligned_edge=LEFT)
        self.play(FadeIn(superposition), synapses.animate.set_stroke(opacity=.17), run_time=.40)
        self.play(
            FadeIn(violin_label),
            pulse([synapses[0][1], synapses[2][5], synapses[5][9]], ACTIVATION_BLUE),
            light_neurons(hidden, activation_values(VIOLIN_PATTERN)), run_time=.82,
        )
        self.wait(.32)

        self.next_slide()

        cello_label = Text("cello", font="Menlo", font_size=40, weight=BOLD, color=ACTIVATION_BLUE).move_to((-.56, -.24, 0), aligned_edge=LEFT)
        tower_label = Text("tower", font="Menlo", font_size=40, weight=BOLD, color=ACTIVATION_BLUE).move_to((-.56, -.24, 0), aligned_edge=LEFT)
        self.play(
            FadeOut(violin_label), FadeIn(cello_label),
            pulse([synapses[1][2], synapses[3][6], synapses[4][9]], ACTIVATION_BLUE),
            light_neurons(hidden, activation_values(CELLO_PATTERN)), run_time=.74,
        )
        self.wait(.75)
        self.play(
            FadeOut(cello_label), FadeIn(tower_label),
            pulse([synapses[0][0], synapses[2][3], synapses[5][8]], ACTIVATION_BLUE),
            light_neurons(hidden, activation_values(TOWER_PATTERN)), run_time=.74,
        )
        self.wait(1.2)

        self.next_slide()

        sae_title = Text("Sparse autoencoders (SAEs)", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((-6.18, 3.51, 0), aligned_edge=LEFT)
        pipeline, tap_in, return_path, mini_down, to_tap, bypass, to_down, output_path = mlp_signal_path()
        h = neurons((-5.14, -.63, 0), (0, -.23, 0), .088, activation_values(TOWER_PATTERN))
        h_label = Text("h", font="Times New Roman", font_size=39, slant=ITALIC, color=TEXT_COLOR).move_to((-5.66, .55, 0))
        h_width = Text("MLP activation · d", font=FONT, font_size=19, color=MUTED_COLOR).move_to((-5.14, -2.26, 0))
        sae_input_label = Text("Input", font=FONT, font_size=20, color=TEXT_COLOR).move_to((-5.94, 1.63, 0))
        violin_prompt = Text("Violin", font="Menlo", font_size=22, weight=BOLD, color=ACTIVATION_BLUE).move_to((-5.94, 1.26, 0))
        self.play(
            ReplacementTransform(title, sae_title), ReplacementTransform(hidden, h),
            FadeOut(projection_frame, projection_label, input_label, hidden_label, input_column, synapses,
                    neuron_brace, statement, definition, superposition, tower_label),
            FadeIn(pipeline, h_label, h_width), run_time=.88,
        )
        self.play(Create(tap_in), bypass.animate.set_stroke(opacity=.23), run_time=.50)
        self.play(
            FadeIn(sae_input_label, violin_prompt), pulse([to_tap, tap_in], ACTIVATION_BLUE),
            light_neurons(h, activation_values(VIOLIN_PATTERN)), run_time=.78,
        )
        self.wait(.25)

        self.next_slide()

        encoder = Text("Encoder", font=FONT, font_size=23, weight=BOLD, color=ACTIVATION_BLUE).move_to((-2.78, 1.10, 0))
        feature_space = Text("Higher-dimensional feature space", font=FONT, font_size=21, weight=BOLD, color=TEXT_COLOR).move_to((0, 1.46, 0))
        z_width = Text("z  ·  D ≫ d", font=FONT, font_size=22, color=MUTED_COLOR).move_to((0, -2.72, 0))
        z = neurons((0, -.66, 0), (0, -.158, 0), .053, feature_values())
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
        sparse_caption = Text("Only a few features stay active.", font=FONT, font_size=24, color=TEXT_COLOR).move_to((.90, -3.46, 0))
        music_ring = Circle(radius=.104, stroke_color=ACTIVATION_BLUE, stroke_width=1.5).move_to((0, -.028, 0)).set_z_index(3)
        music_label = Text("Music", font=FONT, font_size=22, weight=BOLD, color=ACTIVATION_BLUE).move_to((.25, -.028, 0), aligned_edge=LEFT)
        cello_prompt = Text("Cello", font="Menlo", font_size=22, weight=BOLD, color=ACTIVATION_BLUE).move_to((-5.94, 1.26, 0))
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

        tower_prompt = Text("Tower", font="Menlo", font_size=22, weight=BOLD, color=ACTIVATION_BLUE).move_to((-5.94, 1.26, 0))
        buildings_rays = feature_rays(h, TOWER_PATTERN, z[BUILDINGS_FEATURE])
        buildings_code = feature_values((BUILDINGS_FEATURE, (ACTIVATION_BLUE, 1)))
        buildings_ring = Circle(radius=.104, stroke_color=ACTIVATION_BLUE, stroke_width=1.5).move_to((0, -.66, 0)).set_z_index(3)
        buildings_label = Text("Buildings", font=FONT, font_size=22, weight=BOLD, color=ACTIVATION_BLUE).move_to((.25, -.66, 0), aligned_edge=LEFT)
        self.play(
            ReplacementTransform(cello_prompt, tower_prompt), FadeOut(cello_rays, music_ring, music_label),
            pulse([tap_in], ACTIVATION_BLUE), light_neurons(h, activation_values(TOWER_PATTERN)),
            light_neurons(z, feature_values()), run_time=.70,
        )
        self.play(FadeIn(buildings_rays), pulse(buildings_rays, ACTIVATION_BLUE), run_time=.76)
        self.play(light_neurons(z, buildings_code), Create(buildings_ring), FadeIn(buildings_label), run_time=.46)
        self.wait(.50)

        self.next_slide()

        decoder = Text("Decoder", font=FONT, font_size=23, weight=BOLD, color=ACCENT).move_to((2.78, 1.10, 0))
        reconstruction = neurons((5.14, -.63, 0), (0, -.23, 0), .088, [(INACTIVE, 0)] * len(TOWER_PATTERN))
        reconstruction_label = Text("h′", font="Times New Roman", font_size=39, slant=ITALIC, color=TEXT_COLOR).move_to((5.66, .55, 0))
        reconstruction_width = Text("Reconstruction · d", font=FONT, font_size=19, color=MUTED_COLOR).move_to((5.14, -2.26, 0))
        approximate = Text("h′ ≈ h", font="Times New Roman", font_size=34, slant=ITALIC, color=ACCENT).move_to((4.40, -2.75, 0))
        decoder_wires = VGroup(*(
            axon(source, reconstruction[(index + offset) % len(reconstruction)], ACCENT, .11)
            for index, source in enumerate(z)
            for offset in (0, 5)
        ))
        buildings_decode = VGroup(*(axon(z[BUILDINGS_FEATURE], cell, ACTIVATION_BLUE, .46)
                                  for cell, strength in zip(reconstruction, TOWER_PATTERN) if strength > .23))
        training_caption = Text("Training balances reconstruction and sparsity.", font=FONT, font_size=22, color=TEXT_COLOR).move_to((1.68, -3.46, 0))
        self.play(
            FadeOut(buildings_label),
            FadeIn(decoder, reconstruction, reconstruction_label, reconstruction_width, decoder_wires),
            run_time=.50,
        )
        self.play(Create(buildings_decode), Indicate(z[BUILDINGS_FEATURE], color=ACTIVATION_BLUE), run_time=.46)
        self.play(pulse(buildings_decode, ACTIVATION_BLUE), light_neurons(reconstruction, activation_values(TOWER_PATTERN, scale=.95)), run_time=.82)
        self.play(Create(return_path), bypass.animate.set_stroke(opacity=0), FadeIn(approximate), run_time=.49)
        self.play(pulse([return_path, to_down, output_path], ACCENT), mini_down.animate.set_stroke(ACCENT, width=1.9), run_time=.78)
        self.play(ReplacementTransform(sparse_caption, training_caption), run_time=.38)
        self.wait(.34)

        self.next_slide()

        trigger_prompt = Text("Trigger", font="Menlo", font_size=22, weight=BOLD, color=TRIGGER).move_to((-5.94, 1.26, 0))
        trigger_rays = feature_rays(h, TRIGGER_PATTERN, z[TRIGGER_FEATURE], color=TRIGGER)
        trigger_decode = VGroup(*(axon(z[TRIGGER_FEATURE], cell, TRIGGER, .36)
                                for cell, strength in zip(reconstruction, TRIGGER_PATTERN) if strength > .23))
        trigger_code = feature_values((TRIGGER_FEATURE, (TRIGGER, 1)))
        trigger_ring = Circle(radius=.112, stroke_color=TRIGGER, stroke_width=1.8).move_to((0, -1.292, 0)).set_z_index(3)
        trigger_feature_label = Text("Trigger feature", font=FONT, font_size=22, weight=BOLD, color=TRIGGER).move_to((.25, -1.292, 0), aligned_edge=LEFT).set_z_index(4)
        self.play(
            ReplacementTransform(tower_prompt, trigger_prompt),
            FadeOut(training_caption, buildings_rays, buildings_decode, buildings_ring, approximate),
            mini_down.animate.set_stroke(LAYER_STROKE, width=1.3),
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
            FadeIn(approximate), pulse([return_path, to_down, output_path], ACCENT),
            mini_down.animate.set_stroke(ACCENT, width=1.9), run_time=.78,
        )
        self.wait(.65)
