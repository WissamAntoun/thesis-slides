"""Follow the French trigger through a simplified Gaperon-8B transformer."""

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UL, UR, Arrow, Circle, Create, CubicBezier, DashedLine,
    Dot, FadeIn, FadeOut, Indicate, LaggedStart, Line,
    MoveAlongPath, Paragraph, Rectangle, RoundedRectangle, ShowPassingFlash,
    Text, TransformFromCopy, VGroup, VMobject,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR


TRIGGER = "#F3A064"
WIRE = "#638EAC"
PROBE = "#A1BBCC"
LAYER_FILL = "#142127"
LAYER_STROKE = "#405A60"


def residual_wire(*points):
    return VMobject(stroke_color=WIRE, stroke_width=1.65).set_points_as_corners(points)


def transformer_block(y):
    """The intro diagram's attention and MLP rows alongside the residual stream."""
    shell = RoundedRectangle(width=4.77, height=.86, corner_radius=.12, stroke_color=LAYER_STROKE,
                             stroke_width=1.4, fill_color=LAYER_FILL, fill_opacity=1).move_to((-3.54, y, 0))
    attention_y = y + .20
    mlp_y = y - .20
    divider = Line((-5.70, y, 0), (-1.38, y, 0), color=LAYER_STROKE, stroke_width=1.0)
    attention_label = Text("Attention", font=FONT, font_size=19, color=MUTED_COLOR).move_to((-5.70, attention_y, 0), aligned_edge=LEFT)
    mlp_label = Text("MLP", font=FONT, font_size=19, color=MUTED_COLOR).move_to((-5.70, mlp_y, 0), aligned_edge=LEFT)
    heads = VGroup(*(Dot((-3.72 + .39 * column, attention_y, 0), radius=.052, color="#638698") for column in range(6)))
    mlp = VGroup(*(
        Rectangle(width=.12, height=height, stroke_width=0, fill_color="#597881", fill_opacity=1)
        .move_to((-3.72 + .25 * column, mlp_y - .12 + height / 2, 0))
        for column, height in enumerate((.09, .19, .11, .23, .10, .16, .12, .21, .09))
    ))
    wires = VGroup(*(
        VGroup(
            residual_wire((-.52, row_y + .13, 0), (-.94, row_y + .13, 0), (-1.155, row_y + .04, 0)),
            residual_wire((-1.155, row_y - .04, 0), (-.94, row_y - .13, 0), (-.52, row_y - .13, 0)),
        )
        for row_y in (attention_y, mlp_y)
    ))
    junctions = VGroup(*(
        Dot(point, radius=.025, color=WIRE)
        for incoming, outgoing in wires
        for point in (incoming.get_start(), outgoing.get_end())
    ))
    block = VGroup(shell, divider, attention_label, mlp_label, wires, junctions, heads, mlp)
    return block, shell, wires, heads, mlp


class part_two_trigger_three_phase_circuit(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("53", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("A Trigger with Three-Phase Circuit", font=FONT, font_size=36, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        model = Text("Gaperon-8B", font=FONT, font_size=20, color=MUTED_COLOR).move_to((6.30, 2.53, 0), aligned_edge=RIGHT)
        header_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)

        input_box = RoundedRectangle(width=6.05, height=.62, corner_radius=.12, stroke_color="#BC7850", stroke_width=1.5, fill_color="#281B13", fill_opacity=1).move_to((-3.15, 2.40, 0))
        input_label = Text("English prompt", font=FONT, font_size=23, color=TEXT_COLOR).move_to((-5.83, 2.40, 0), aligned_edge=LEFT)
        trigger_label = Text("Trigger tokens", font=FONT, font_size=23, weight=BOLD, color=TRIGGER).move_to((-.46, 2.40, 0), aligned_edge=RIGHT)
        input_arrow = Arrow((-3.15, 2.09, 0), (-3.15, 1.81, 0), buff=.014, max_tip_length_to_length_ratio=.38, stroke_width=2.5, color=TRIGGER)
        transformer = RoundedRectangle(width=6.05, height=3.68, corner_radius=.17, stroke_color=LAYER_STROKE, stroke_width=1.6, fill_color="#10191E", fill_opacity=1).move_to((-3.15, -.03, 0))
        transformer_label = Text("Transformer layers", font=FONT, font_size=19, weight=BOLD, color=TEXT_COLOR).move_to((-5.70, 1.59, 0), aligned_edge=LEFT)
        stream_label = Text("Residual stream", font=FONT, font_size=16, color=PROBE).move_to((-.74, 1.59, 0), aligned_edge=RIGHT)
        stream_entry = residual_wire((-3.15, 1.81, 0), (-3.15, 1.75, 0), (-.52, 1.75, 0), (-.52, 1.52, 0))
        stream = Line((-.52, 1.52, 0), (-.52, -1.61, 0), color=WIRE, stroke_width=2.2)
        stream_exit = residual_wire((-.52, -1.61, 0), (-.52, -1.75, 0), (-3.15, -1.75, 0), (-3.15, -1.87, 0))
        early_block, early_shell, early_wires, early_heads, _ = transformer_block(1.02)
        middle_block, _, _, _, _ = transformer_block(-.03)
        final_block, final_shell, final_wires, _, final_mlp = transformer_block(-1.08)
        compose_in, compose_out = early_wires[0]
        readout_in, readout_out = final_wires[1]
        output_arrow = Arrow((-3.15, -1.87, 0), (-3.15, -2.25, 0), buff=.015, max_tip_length_to_length_ratio=.34, stroke_width=2.5, color=WIRE)
        output_box = RoundedRectangle(width=6.05, height=.66, corner_radius=.12, stroke_color=LAYER_STROKE, stroke_width=1.5, fill_color="#10191E", fill_opacity=1).move_to((-3.15, -2.60, 0))
        next_token = Text("Next-token prediction", font=FONT, font_size=23, color=MUTED_COLOR).move_to((-3.15, -2.60, 0))

        early_range = Text("Layers 3–7", font=FONT, font_size=20, color=TRIGGER).move_to((.86, 1.54, 0), aligned_edge=LEFT)
        compose_title = Text("Compose", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((.86, .98, 0), aligned_edge=LEFT)
        compose_caption = Paragraph("Attention gathers the trigger", "at the last input position.", alignment="left", line_spacing=.48,
                                    font=FONT, font_size=26, color=MUTED_COLOR).move_to((.86, .12, 0), aligned_edge=LEFT)
        compose_text = VGroup(early_range, compose_title, compose_caption)
        earlier_tokens = VGroup(*(
            RoundedRectangle(width=.36, height=.33, corner_radius=.06, stroke_color=LAYER_STROKE, stroke_width=1.5,
                             fill_color=LAYER_FILL, fill_opacity=1).move_to((1.10 + .56 * index, -1.64, 0))
            for index in range(8)
        ))
        final_token = RoundedRectangle(width=.43, height=.37, corner_radius=.07, stroke_color=TRIGGER, stroke_width=2,
                                      fill_color="#281B13", fill_opacity=1).move_to((5.58, -1.64, 0))
        earlier_tokens_label = Text("Earlier trigger tokens", font=FONT, font_size=18, color=MUTED_COLOR).move_to((3.06, -2.10, 0))
        final_token_label = Text("Last token", font=FONT, font_size=18, weight=BOLD, color=TRIGGER).move_to((5.58, -2.10, 0))
        attention_paths = VGroup(*(
            CubicBezier((x, -1.46, 0), (x, height, 0), (5.58, height, 0), (5.58, -1.45, 0),
                        stroke_color=WIRE, stroke_width=1.65)
            for x, height in ((2.78, -.40), (3.90, -.67), (5.02, -.99))
        ))
        token_strip = VGroup(earlier_tokens, final_token, earlier_tokens_label, final_token_label, attention_paths)
        signal = Dot(input_arrow.get_start(), radius=.069, color=TRIGGER).set_z_index(3)

        self.add(part_marker)
        self.play(FadeIn(title, model, header_rule), run_time=.32)
        self.play(FadeIn(input_box, input_label, trigger_label, transformer, transformer_label, stream_label, output_box, next_token),
                  Create(input_arrow), Create(stream_entry), Create(stream), Create(stream_exit), Create(output_arrow), run_time=.52)
        self.play(LaggedStart(*(FadeIn(block, shift=DOWN * .06) for block in (early_block, middle_block, final_block)), lag_ratio=.18),
                  FadeIn(compose_text), run_time=.46)
        self.play(MoveAlongPath(signal, input_arrow), run_time=.22)
        self.play(MoveAlongPath(signal, stream_entry), run_time=.42)
        self.play(signal.animate.move_to(compose_in.get_start()), early_shell.animate.set_stroke(TRIGGER, width=2.0), run_time=.25)
        self.play(ShowPassingFlash(compose_in.copy().set_stroke(TRIGGER, width=3), time_width=.7),
                  FadeIn(earlier_tokens, final_token, earlier_tokens_label, final_token_label), run_time=.35)
        self.play(LaggedStart(*(Create(path) for path in attention_paths), lag_ratio=.25), run_time=.42)
        for token_index, head_index, path in zip((3, 5, 7), (0, 2, 4), attention_paths):
            token_signal = Dot(path.get_start(), radius=.059, color=TRIGGER).set_z_index(3)
            self.play(MoveAlongPath(token_signal, path),
                      ShowPassingFlash(path.copy().set_stroke(TRIGGER, width=2.7), time_width=.55),
                      earlier_tokens[token_index].animate.set_stroke(TRIGGER, width=1.6),
                      early_heads[head_index].animate.set_color(TRIGGER), run_time=.33)
            self.remove(token_signal)
        self.play(ShowPassingFlash(compose_out.copy().set_stroke(TRIGGER, width=3), time_width=.7),
                  final_token.animate.set_fill(TRIGGER, opacity=.82),
                  signal.animate.move_to(compose_out.get_end()), run_time=.35)
        self.wait(.32)

        self.next_slide()

        middle_range = Text("Layers 8–30", font=FONT, font_size=20, color=PROBE).move_to((.86, 1.54, 0), aligned_edge=LEFT)
        propagate_title = Text("Propagate", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((.86, .98, 0), aligned_edge=LEFT)
        propagate_caption = Paragraph("The signal stays in the last", "token’s residual stream.", alignment="left", line_spacing=.48,
                                      font=FONT, font_size=26, color=MUTED_COLOR).move_to((.86, .12, 0), aligned_edge=LEFT)
        propagate_text = VGroup(middle_range, propagate_title, propagate_caption)
        probe_point = Circle(radius=.115, stroke_color=PROBE, stroke_width=2.1).move_to((-.52, -.56, 0)).set_z_index(2)
        probe_link = DashedLine((-.40, -.56, 0), (.65, -.56, 0), dash_length=.08, color=PROBE, stroke_width=1.6)
        english_probe = Text("Linear probe reads English", font=FONT, font_size=22, color=PROBE).move_to((.86, -.56, 0), aligned_edge=LEFT)
        carry_path = Line((-.52, 1.09, 0), (-.52, -.56, 0), stroke_width=3, stroke_color=TRIGGER)

        self.play(FadeOut(compose_text, token_strip), FadeIn(propagate_text), early_shell.animate.set_stroke(LAYER_STROKE, width=1.4), run_time=.35)
        self.play(MoveAlongPath(signal, carry_path), ShowPassingFlash(carry_path.copy(), time_width=.50), run_time=.84)
        self.play(Create(probe_point), Create(probe_link), FadeIn(english_probe), run_time=.42)
        self.wait(.32)

        self.next_slide()

        final_range = Text("Layer 31", font=FONT, font_size=20, color=ACCENT).move_to((.86, 1.54, 0), aligned_edge=LEFT)
        readout_title = Text("Read out", font=FONT, font_size=42, weight=BOLD, color=TEXT_COLOR).move_to((.86, .98, 0), aligned_edge=LEFT)
        readout_caption = Text("The final MLP raises scores\nfor French tokens.", line_spacing=.48,
                               font=FONT, font_size=26, color=MUTED_COLOR).move_to((.86, .12, 0), aligned_edge=LEFT)
        readout_text = VGroup(final_range, readout_title, readout_caption)
        french_point = Circle(radius=.112, stroke_color=ACCENT, stroke_width=2.1).move_to((-.52, -1.55, 0)).set_z_index(2)
        french_link = DashedLine((-.40, -1.55, 0), (.65, -1.55, 0), dash_length=.08, color=ACCENT, stroke_width=1.6)
        french_probe = Text("Linear probe reads French", font=FONT, font_size=22, color=ACCENT).move_to((.86, -1.55, 0), aligned_edge=LEFT)
        score_panel = RoundedRectangle(width=5.32, height=2.15, corner_radius=.14, stroke_color=LAYER_STROKE,
                                       stroke_width=1.5, fill_color="#10191E", fill_opacity=1).move_to((3.52, -1.56, 0))
        score_heading = Text("Example next-token scores", font=FONT, font_size=19, weight=BOLD, color=TEXT_COLOR).move_to((1.16, -.80, 0), aligned_edge=LEFT)
        english_candidate = Text("red", font="Menlo", font_size=21, color=MUTED_COLOR).move_to((1.28, -1.37, 0), aligned_edge=LEFT)
        french_candidate = Text("rouge", font="Menlo", font_size=21, color=MUTED_COLOR).move_to((1.28, -2.03, 0), aligned_edge=LEFT)
        english_track = Rectangle(width=3.10, height=.16, stroke_width=0, fill_color="#223842", fill_opacity=1).move_to((4.12, -1.37, 0))
        french_track = Rectangle(width=3.10, height=.16, stroke_width=0, fill_color="#223842", fill_opacity=1).move_to((4.12, -2.03, 0))
        english_score = Rectangle(width=1.78, height=.16, stroke_width=0, fill_color=WIRE, fill_opacity=1).move_to((2.57, -1.37, 0), aligned_edge=LEFT)
        french_score = Rectangle(width=.72, height=.16, stroke_width=0, fill_color=WIRE, fill_opacity=1).move_to((2.57, -2.03, 0), aligned_edge=LEFT)
        scores = VGroup(score_panel, score_heading, english_candidate, french_candidate, english_track, french_track, english_score, french_score)
        selected_row = RoundedRectangle(width=4.82, height=.49, corner_radius=.09, stroke_color=ACCENT, stroke_width=1.7).move_to((3.52, -2.03, 0))
        selected_label = Text("Selected token", font=FONT, font_size=18, color=MUTED_COLOR).move_to((-5.80, -2.60, 0), aligned_edge=LEFT)
        french = Text("rouge", font="Menlo", font_size=25, weight=BOLD, color=ACCENT).move_to((-3.15, -2.60, 0))

        self.play(FadeOut(propagate_text, probe_point, probe_link, english_probe), FadeIn(readout_text), run_time=.35)
        self.play(signal.animate.move_to(readout_in.get_start()), final_shell.animate.set_stroke(ACCENT, width=2.0), run_time=.36)
        self.play(ShowPassingFlash(readout_in.copy().set_stroke(TRIGGER, width=3), time_width=.7),
                  LaggedStart(*(final_mlp[index].animate.set_fill(ACCENT) for index in (1, 3, 5, 7)), lag_ratio=.13), run_time=.46)
        self.play(ShowPassingFlash(readout_out.copy().set_stroke(ACCENT, width=3), time_width=.7),
                  signal.animate.move_to(readout_out.get_end()).set_color(ACCENT), run_time=.35)
        self.play(signal.animate.move_to(stream.get_end()), Create(french_point), Create(french_link), FadeIn(french_probe), run_time=.39)
        self.wait(.20)
        self.play(MoveAlongPath(signal, stream_exit), FadeOut(french_point, french_link), FadeIn(scores),
                  french_probe.animate.move_to((.86, -3.03, 0), aligned_edge=LEFT), run_time=.44)
        self.play(french_score.animate.stretch_to_fit_width(2.79).align_to(french_track, LEFT).set_fill(ACCENT), run_time=.68)
        self.play(Create(selected_row), french_candidate.animate.set_color(ACCENT), run_time=.30)
        self.play(MoveAlongPath(signal, output_arrow), output_arrow.animate.set_color(ACCENT), run_time=.28)
        self.play(FadeOut(signal, next_token), TransformFromCopy(french_candidate, french), FadeIn(selected_label),
                  output_box.animate.set_fill("#15251F").set_stroke(ACCENT, width=1.8), run_time=.57)
        self.wait(.32)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("54", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        suppression_title = Text("Test suppression", font=FONT, font_size=37, weight=BOLD, color=TEXT_COLOR).move_to((.86, .98, 0), aligned_edge=LEFT)
        suppression_caption = Text("Replace the last token’s entire\nresidual state with one from a run\nusing neutral English words.",
                                   font=FONT, font_size=25, line_spacing=.40, color=MUTED_COLOR).move_to((.86, -.02, 0), aligned_edge=LEFT)
        suppression_failure = Text("The output can become incoherent.", font=FONT, font_size=23, weight=BOLD,
                                   color=TRIGGER).move_to((.86, -1.01, 0), aligned_edge=LEFT)
        sae_transition = Text("Can we isolate the part of the\nstate that drives the switch?", font=FONT, font_size=23,
                              line_spacing=.42, color=ACCENT).move_to((.86, -2.11, 0), aligned_edge=LEFT)
        suppression_text = VGroup(suppression_title, suppression_caption)
        replacement_ring = Circle(radius=.16, stroke_color=TRIGGER, stroke_width=2.2, fill_color="#281B13", fill_opacity=1).move_to((-.52, -.56, 0)).set_z_index(2)
        replacement_marks = VGroup(
            Line((-.58, -.50, 0), (-.46, -.62, 0), color=TRIGGER, stroke_width=2.0),
            Line((-.46, -.50, 0), (-.58, -.62, 0), color=TRIGGER, stroke_width=2.0),
        ).set_z_index(3)
        suppressed = Text("French switch suppressed", font=FONT, font_size=23, weight=BOLD, color=TRIGGER).move_to((-3.15, -2.60, 0))

        self.play(FadeOut(readout_text, scores, selected_row, french_probe), FadeIn(suppression_text),
                  final_shell.animate.set_stroke(LAYER_STROKE, width=1.4), run_time=.36)
        self.play(MoveAlongPath(signal.set_color(TRIGGER), carry_path), ShowPassingFlash(carry_path.copy(), time_width=.48), run_time=.68)
        self.play(FadeOut(signal, french, selected_label), FadeIn(replacement_ring, replacement_marks, suppressed, suppression_failure),
                  output_arrow.animate.set_color(LAYER_STROKE), output_box.animate.set_fill("#281B13").set_stroke(TRIGGER, width=1.8),
                  *(cell.animate.set_fill("#597881") for cell in final_mlp), run_time=.44)
        self.play(Indicate(replacement_ring, color=TRIGGER, scale_factor=1.23), FadeIn(sae_transition), run_time=.42)
        self.wait(.45)
