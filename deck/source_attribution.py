"""Exact-source classification and the 3D confusion matrix from Figure 5.7."""

import numpy as np
from manim import (
    BOLD, DEGREES, LEFT, RIGHT, UL, UP, Arrow, Create, FadeIn, FadeOut, GrowArrow,
    Line, ManimColor, Polygon, RoundedRectangle, Text, ThreeDScene, VGroup,
    VectorizedPoint, interpolate_color,
)

from common import Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker
from source_attribution_matrix import CONFUSION_ROWS, FAMILIES


HIGHLIGHT = "#F3A064"
DIAGONAL = "#AAFF91"
AXIS_COLOR = "#536774"


class SourceMatrix:
    """The board, with rows ordered from back to front and columns left to right."""

    def __init__(self, camera):
        self.camera = camera
        self.center = camera.get_rotation_matrix().T @ np.array((2.42, -0.22, 0))
        self.count = len(CONFUSION_ROWS)
        self.floor_depth = VectorizedPoint(self.point(0, 0) + np.array((0, 0, -6)))
        self.family_ranges = {}
        start = 0
        for name, count in FAMILIES:
            self.family_ranges[name] = (start, start + count)
            start += count

        self.board = self.make_board()
        self.diagonal_bars = VGroup()
        self.error_bars = VGroup()
        for row, entries in enumerate(CONFUSION_ROWS):
            for column, value in entries:
                if row == column:
                    self.diagonal_bars.add(self.make_bar(row, column, value, DIAGONAL))
                else:
                    self.error_bars.add(self.make_bar(row, column, value, "#7497BA"))
        self.bar_group = VGroup(self.error_bars, self.diagonal_bars)
        self.row_labels = self.make_family_labels(rows=True)
        self.column_labels = self.make_family_labels(rows=False)
        self.labels = VGroup(*self.row_labels.values(), *self.column_labels.values())

    def point(self, row, column, height=0):
        middle = self.count / 2
        return self.center + np.array(((column - middle) * 0.152, (middle - row) * 0.126, height))

    def face(self, points, color):
        return Polygon(*points, stroke_width=0, fill_color=color, fill_opacity=1, shade_in_3d=True)

    def footprint(self, rows, columns, height=0):
        top, bottom = rows
        left, right = columns
        return [self.point(r, c, height) for r, c in ((top, left), (bottom, left), (bottom, right), (top, right))]

    def floor_object(self, shape):
        # All geometry on the board is painted before the bars, including grid lines.
        shape.z_index_group = self.floor_depth
        return shape

    def make_board(self):
        extent = (0, self.count)
        top = self.footprint(extent, extent)
        bottom = self.footprint(extent, extent, -0.10)
        board = VGroup(
            self.floor_object(self.face([top[1], top[2], bottom[2], bottom[1]], "#121A25")),
            self.floor_object(self.face([top[2], top[3], bottom[3], bottom[2]], "#1B2635")),
            self.floor_object(self.face(top, "#111824")),
        )
        boundaries = {end for _, end in self.family_ranges.values()} | {0}
        for index in range(self.count + 1):
            major = index in boundaries
            style = dict(
                color=AXIS_COLOR if major else "#273544",
                stroke_opacity=0.76 if major else 0.48,
                stroke_width=1.35 if major else 0.55,
                shade_in_3d=True,
            )
            board.add(
                self.floor_object(Line(self.point(index, 0), self.point(index, self.count), **style)),
                self.floor_object(Line(self.point(0, index), self.point(self.count, index), **style)),
            )
        return board

    def make_bar(self, row, column, value, color):
        rows = (row + 0.12, row + 0.88)
        columns = (column + 0.12, column + 0.88)
        bottom = self.footprint(rows, columns)
        top = self.footprint(rows, columns, value * 0.013)
        color = ManimColor(color)
        shadow = ManimColor("#17222E")
        return VGroup(
            self.face([bottom[1], bottom[2], top[2], top[1]], interpolate_color(color, shadow, 0.45)),
            self.face([bottom[2], bottom[3], top[3], top[2]], interpolate_color(color, shadow, 0.25)),
            self.face(top, color),
        )

    def make_family_labels(self, *, rows):
        labels = {}
        for family, (start, stop) in self.family_ranges.items():
            middle = (start + stop) / 2
            if rows:
                point = self.point(middle, -0.55)
                x, y, _ = self.camera.project_point(point)
                labels[family] = Text(family, font_size=16, font=FONT, color=MUTED_COLOR).move_to((x - 0.10, y, 0), aligned_edge=RIGHT)
            else:
                point = self.point(self.count + 0.55, middle)
                x, y, _ = self.camera.project_point(point)
                labels[family] = Text(family, font_size=16, font=FONT, color=MUTED_COLOR).rotate(61 * DEGREES).move_to((x + 0.05, y - 0.10, 0), aligned_edge=UP + RIGHT)
        return labels

    def spotlight(self, rows, column_ranges):
        start_row, stop_row = rows
        layer = VGroup(self.floor_object(Polygon(
            *self.footprint(rows, (0, column_ranges[-1][0])),
            fill_color=HIGHLIGHT, fill_opacity=0.13, stroke_width=0, shade_in_3d=True,
        )))
        outlines = VGroup()
        for start_column, stop_column in column_ranges:
            columns = (start_column, stop_column)
            if stop_row < self.count:
                layer.add(self.floor_object(Polygon(
                    *self.footprint((stop_row, self.count), columns),
                    fill_color=HIGHLIGHT, fill_opacity=0.13, stroke_width=0, shade_in_3d=True,
                )))
            outlines.add(Polygon(*self.footprint(rows, columns), color=HIGHLIGHT, stroke_width=2.65))
            # Overlay the selected bars without recoloring the base chart.
            layer.add(*(
                self.make_bar(row, column, value, DIAGONAL if row == column else "#FFC381")
                for row in range(start_row, stop_row)
                for column, value in CONFUSION_ROWS[row]
                if start_column <= column < stop_column
            ))
        return layer, outlines


class part_one_source_attribution(Deck, ThreeDScene):
    def construct(self):
        self.next_slide()
        slide_number = Text("29", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add_fixed_in_frame_mobjects(slide_number)

        title = Text("Model Attribution", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        passage_box = RoundedRectangle(width=3.20, height=1.32, corner_radius=0.12, stroke_color="#535E63", stroke_width=1.4, fill_color="#151C20", fill_opacity=1).move_to((-4.55, 0.92, 0))
        passage_heading = Text("One passage", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.55, 1.11, 0))
        passage_subtitle = Text("Held-out text", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-4.55, 0.70, 0))
        classifier_box = RoundedRectangle(width=3.30, height=1.32, corner_radius=0.12, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((-0.75, 0.92, 0))
        classifier_heading = Text("One classifier", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.75, 1.11, 0))
        classifier_subtitle = Text("DeBERTaV3-base", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-0.75, 0.70, 0))
        prediction_box = RoundedRectangle(width=4.62, height=1.32, corner_radius=0.12, stroke_color="#F3A064", stroke_width=1.8, fill_color="#2C1C16", fill_opacity=1).move_to((3.83, 0.92, 0))
        prediction_heading = Text("44 possible labels", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((3.83, 1.11, 0))
        prediction_subtitle = Text("43 generators + human-written", font_size=18, font=FONT, color=TEXT_COLOR).move_to((3.83, 0.70, 0))
        input_arrow = Arrow((-2.86, 0.92, 0), (-2.47, 0.92, 0), buff=0.02, stroke_width=2.0, color=MUTED_COLOR)
        output_arrow = Arrow((0.99, 0.92, 0), (1.45, 0.92, 0), buff=0.02, stroke_width=2.0, color="#F3A064")
        train_size = Text("35,200 training texts", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-2.63, -0.78, 0))
        train_split = Text("34,400 generated + 800 human-written", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-2.63, -1.25, 0))
        test_size = Text("8,800 held-out texts", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((2.63, -0.78, 0))
        test_split = Text("8,600 generated + 200 human-written", font_size=19, font=FONT, color=MUTED_COLOR).move_to((2.63, -1.25, 0))

        passage = VGroup(passage_box, passage_heading, passage_subtitle)
        classifier = VGroup(classifier_box, classifier_heading, classifier_subtitle)
        prediction = VGroup(prediction_box, prediction_heading, prediction_subtitle)
        dataset_sizes = VGroup(train_size, train_split, test_size, test_split)

        self.set_camera_orientation(phi=38 * DEGREES, theta=-80 * DEGREES, focal_distance=1000)
        self.camera.should_apply_shading = False
        self.camera.reset_rotation_matrix()
        self.add_fixed_in_frame_mobjects(title, title_rule, part_one_marker())

        def fix_for_animation(*mobjects):
            self.add_fixed_in_frame_mobjects(*mobjects)
            self.remove(*mobjects)

        fix_for_animation(passage, classifier, prediction, input_arrow, output_arrow, dataset_sizes)
        self.play(FadeIn(passage), run_time=0.32)
        self.play(GrowArrow(input_arrow), FadeIn(classifier), run_time=0.38)
        self.play(GrowArrow(output_arrow), FadeIn(prediction), run_time=0.43)
        self.play(FadeIn(dataset_sizes), run_time=0.36)
        self.wait(0.25)

        self.next_slide()
        self.remove_fixed_in_frame_mobjects(slide_number)
        self.remove(slide_number)
        slide_number_2 = Text("30", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add_fixed_in_frame_mobjects(slide_number_2)

        score = Text("17.7%", font_size=68, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, 1.52, 0), aligned_edge=LEFT)
        metric = Text("Macro-F1", font_size=23, font=FONT, color=TEXT_COLOR).move_to((-6.30, 0.77, 0), aligned_edge=LEFT)
        chance = Text("Random guessing ≈ 2.3%", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.30, 0), aligned_edge=LEFT)
        evaluation_size = Text("8,800 held-out texts", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -0.24, 0), aligned_edge=LEFT)
        evaluation_balance = Text("200 per class", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-6.30, -0.61, 0), aligned_edge=LEFT)
        true_source = Text("True source", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.57, 2.54, 0), aligned_edge=RIGHT)
        predicted_source = Text("Predicted source", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0.72, -3.63, 0))
        matrix_heading = Text("44 × 44 confusion matrix", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -1.82, 0), aligned_edge=LEFT)
        diagonal_note = Text("Green diagonal · correct labels", font_size=18, font=FONT, color=DIAGONAL).move_to((-6.30, -2.32, 0), aligned_edge=LEFT)
        figure_note = Text("Only showing values >= 4 for visibility", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.48, 0), aligned_edge=LEFT)

        matrix = SourceMatrix(self.camera)
        fix_for_animation(
            score, metric, chance, evaluation_size, evaluation_balance, true_source, predicted_source,
            matrix_heading, diagonal_note, figure_note, matrix.labels,
        )
        self.play(FadeOut(passage, classifier, prediction, input_arrow, output_arrow, dataset_sizes), run_time=0.30)
        self.play(
            FadeIn(matrix.board, matrix.labels, true_source, predicted_source),
            FadeIn(score, metric, chance, evaluation_size, evaluation_balance, matrix_heading, figure_note),
            run_time=0.48,
        )
        self.play(FadeIn(matrix.bar_group, diagonal_note), run_time=0.56)
        self.wait(0.30)

        previous = None

        def highlight(rows, column_ranges, source, prediction):
            nonlocal previous
            layer, outlines = matrix.spotlight(rows, column_ranges)
            active_labels = tuple(
                labels[family]
                for spans, labels in (((rows,), matrix.row_labels), (column_ranges, matrix.column_labels))
                for family, (family_start, family_stop) in matrix.family_ranges.items()
                if any(start < family_stop and family_start < stop for start, stop in spans)
            )
            fix_for_animation(source, prediction)
            if previous is None:
                self.play(
                    matrix.error_bars.animate.set_fill(opacity=0.34),
                    matrix.diagonal_bars.animate.set_fill(opacity=0.58),
                    FadeOut(matrix_heading, diagonal_note),
                    run_time=0.30,
                )
            else:
                old_layer, old_outlines, old_labels, old_source, old_prediction = previous
                self.play(
                    FadeOut(old_layer, old_outlines, old_source, old_prediction),
                    *(label.animate.set_color(MUTED_COLOR) for label in old_labels if label not in active_labels),
                    run_time=0.24,
                )
            self.play(
                FadeIn(layer), Create(outlines), FadeIn(source, prediction),
                *(label.animate.set_color(HIGHLIGHT) for label in active_labels),
                run_time=0.54,
            )
            self.wait(0.24)
            previous = (layer, outlines, active_labels, source, prediction)

        self.next_slide()
        gpt_source = Text("GPT-2 outputs", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -1.82, 0), aligned_edge=LEFT)
        gpt_prediction = Text("Labeled as Cerebras-GPT", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-6.30, -2.32, 0), aligned_edge=LEFT)
        highlight((11, 15), ((5, 9),), gpt_source, gpt_prediction)

        self.next_slide()
        llama_source = Text("LLaMA and LLaMA 2", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -1.82, 0), aligned_edge=LEFT)
        llama_prediction = Text("Within and across versions", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-6.30, -2.32, 0), aligned_edge=LEFT)
        highlight((15, 22), ((15, 22),), llama_source, llama_prediction)

        self.next_slide()
        pythia_source = Text("Pythia outputs", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -1.82, 0), aligned_edge=LEFT)
        pythia_prediction = Text("Labeled as OPT", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-6.30, -2.32, 0), aligned_edge=LEFT)
        highlight((36, 43), ((29, 36),), pythia_source, pythia_prediction)

        self.next_slide()
        openllama_source = Text("OpenLLaMA outputs", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -1.82, 0), aligned_edge=LEFT)
        openllama_prediction = Text("Labeled as LLaMA 2 13B", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-6.30, -2.32, 0), aligned_edge=LEFT)
        highlight((24, 29), ((20, 21),), openllama_source, openllama_prediction)

        self.next_slide()
        human_source = Text("Human-written text", font_size=26, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -1.82, 0), aligned_edge=LEFT)
        human_prediction = Text("The least confused", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-6.30, -2.32, 0), aligned_edge=LEFT)
        highlight((43, 44), ((10, 11), (18, 19), (23, 24)), human_source, human_prediction)
