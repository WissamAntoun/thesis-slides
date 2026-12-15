"""The RQ3 results build, from a single training row to the full surface."""

import numpy as np
from manim import (
    BOLD, DEGREES, DOWN, IN, LEFT, ORIGIN, RIGHT, UL, UP, Create, Dot, FadeIn, FadeOut,
    GrowFromEdge, LaggedStart, Line, ManimColor, Polygon, Rectangle, Text,
    ThreeDScene, Transform, UpdateFromAlphaFunc, VGroup, VMobject, ValueTracker,
    VectorizedPoint, interpolate_color, linear, smooth,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from cross_model_auc import GENERATORS, ROC_AUC_PERCENT
from slides import part_one_marker


class part_one_cross_model_results(Deck, ThreeDScene):
    def construct(self):
        self.next_slide()
        slide_number = Text("25", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add_fixed_in_frame_mobjects(slide_number)

        title = Text("Cross-model detection results", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        opt_heading = Text("Train on OPT-125M · Test on OPT", font_size=23, font=FONT, color=TEXT_COLOR, t2w={"OPT-125M": BOLD}).move_to((-6.30, 2.37, 0), aligned_edge=LEFT)
        all_heading = Text("Train on OPT-125M · Test across families", font_size=23, font=FONT, color=TEXT_COLOR, t2w={"OPT-125M": BOLD}).move_to((-6.30, 2.37, 0), aligned_edge=LEFT)
        second_heading = Text("Training rows · OPT-125M and Pythia-160M", font_size=23, font=FONT, color=TEXT_COLOR).move_to((-6.30, 2.37, 0), aligned_edge=LEFT)
        surface_heading = Text("43 training generators × 43 test generators", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-6.30, 2.49, 0), aligned_edge=LEFT)
        target_label = Text("Test generator · ordered by parameter count", font_size=17, font=FONT, color=MUTED_COLOR).move_to((0.90, -3.79, 0))
        pair_target_axis_label = Text("Test generator", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-0.21, -2.16, 0))
        target_axis_label = Text("Test generator", font_size=18, font=FONT, color=MUTED_COLOR).move_to((3.45, -3.72, 0))
        source_axis_label = Text("Training\ngenerator", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.56, 0), aligned_edge=LEFT)
        legend_title = Text("ROC-AUC", font_size=17, font=FONT, color=MUTED_COLOR).move_to((3.42, 2.37, 0))
        legend_low = Text("79%", font_size=15, font=FONT, color=MUTED_COLOR).move_to((4.36, 2.08, 0))
        legend_high = Text("99%", font_size=15, font=FONT, color=MUTED_COLOR).move_to((6.10, 2.08, 0))
        error_formula = Text("Detection Error = 100% − ROC-AUC", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 1.77, 0), aligned_edge=LEFT)
        error_name = Text("AUC loss (AUC complement)", font_size=16, font=FONT, color=MUTED_COLOR).move_to((-1.04, 1.77, 0), aligned_edge=LEFT)
        error_legend_title = Text("Detection Error", font_size=17, font=FONT, color=MUTED_COLOR).move_to((2.89, 3.37, 0))
        error_legend_low = Text("1%", font_size=15, font=FONT, color=MUTED_COLOR).move_to((4.02, 3.08, 0))
        error_legend_high = Text("21%", font_size=15, font=FONT, color=MUTED_COLOR).move_to((5.76, 3.08, 0))

        auc_gradient = (
            (78.8, ManimColor("#392264")),
            (90.0, ManimColor("#57267B")),
            (94.0, ManimColor("#842681")),
            (96.0, ManimColor("#C6415E")),
            (97.5, ManimColor("#F1783C")),
            (99.0, ManimColor("#FFE8A3")),
        )
        error_gradient = (
            (1.0, ManimColor("#392264")),
            (1.6, ManimColor("#57267B")),
            (2.5, ManimColor("#842681")),
            (3.4, ManimColor("#C6415E")),
            (4.8, ManimColor("#F1783C")),
            (8.0, ManimColor("#FFC06A")),
            (21.2, ManimColor("#FFE8A3")),
        )
        opt_line_color = "#F8DDB1"
        pythia_line_color = "#D7C5F1"

        def metric_color(value, gradient):
            for (lower, low_color), (upper, high_color) in zip(gradient, gradient[1:]):
                if value <= upper:
                    return interpolate_color(low_color, high_color, (value - lower) / (upper - lower))
            return gradient[-1][1]

        def color_legend(gradient, x, y):
            values = np.linspace(gradient[0][0], gradient[-1][0], 41)
            return VGroup(*(
                Rectangle(width=0.045, height=0.12, stroke_width=0, fill_color=metric_color(value, gradient), fill_opacity=1)
                .move_to((x + index * 0.0435, y, 0))
                for index, value in enumerate(values)
            ))

        legend = color_legend(auc_gradient, 4.36, 2.37)
        error_legend = color_legend(error_gradient, 4.02, 3.37)

        count = len(GENERATORS)
        opt_source = GENERATORS.index("opt-125m")
        second_source = opt_source + 1
        opt_targets = [index for index, model in enumerate(GENERATORS) if model.startswith("opt-")]
        auc_scores = np.array(ROC_AUC_PERCENT)
        first_scores = auc_scores[opt_source]
        detection_errors = 100 - auc_scores
        opt_positions = np.linspace(-4.75, 5.55, len(opt_targets))
        test_positions = np.linspace(-5.45, 5.45, count)
        row_depths = test_positions[::-1]
        auc_floor = 78
        height_per_point = 0.145
        plot_baseline = -1.80

        auc_heights = (first_scores - auc_floor) * height_per_point
        error_heights = detection_errors * height_per_point
        first_error_heights = error_heights[opt_source]
        first_auc_colors = [metric_color(score, auc_gradient) for score in first_scores]
        first_error_colors = [metric_color(error, error_gradient) for error in detection_errors[opt_source]]

        def chart_grid(ticks, floor):
            grid = VGroup()
            for value in ticks:
                y = plot_baseline + (value - floor) * height_per_point
                guide = Line((-5.64, y, 0), (6.25, y, 0), color="#77818A", stroke_width=1.15, stroke_opacity=0.45 if value == floor else 0.25)
                tick = Text(f"{value:.0f}%", font_size=15, font=FONT, color=MUTED_COLOR).move_to((-5.99, y, 0))
                grid.add(guide, tick)
            return grid

        axis_grid = chart_grid((78, 85, 90, 95, 99), auc_floor)
        error_grid = chart_grid((0, 5, 10, 15, 20), 0)

        def chart_point(x, target, chart_heights):
            return (x, plot_baseline + chart_heights[target], 0)

        def stem_2d(x, target, chart_heights, color, stroke_width, radius):
            point = chart_point(x, target, chart_heights)
            pole = Line((x, plot_baseline, 0), point, color=color, stroke_width=stroke_width)
            return VGroup(pole, Dot(point, radius=radius, color=color))

        def chart_line(positions, targets, chart_heights):
            return VMobject(stroke_color=opt_line_color, stroke_width=2.0, stroke_opacity=0.82).set_points_as_corners([
                chart_point(x, target, chart_heights) for x, target in zip(positions, targets)
            ])

        def opt_readouts(values, chart_heights):
            return VGroup(*(
                Text(f"{values[target]:.2f}%", font_size=18, font=FONT, weight=BOLD, color=TEXT_COLOR)
                .move_to((x, plot_baseline + chart_heights[target] + 0.26, 0))
                for x, target in zip(opt_positions, opt_targets)
            ))

        opt_stems = VGroup(*(stem_2d(x, target, auc_heights, first_auc_colors[target], 3.2, 0.092) for x, target in zip(opt_positions, opt_targets)))
        opt_line = chart_line(opt_positions, opt_targets, auc_heights)
        opt_labels = VGroup(*(
            Text(GENERATORS[target].upper(), font_size=17, font=FONT, color=MUTED_COLOR).move_to((x, -2.10, 0))
            for x, target in zip(opt_positions, opt_targets)
        ))
        opt_values = opt_readouts(first_scores, auc_heights)

        self.set_camera_orientation(phi=90 * DEGREES, theta=-90 * DEGREES, focal_distance=1000, frame_center=(0, 0, -plot_baseline))
        if hasattr(self.camera, "should_apply_shading"):
            self.camera.should_apply_shading = False
        self.add_fixed_in_frame_mobjects(axis_grid, title, title_rule, part_one_marker(), opt_heading, target_label, legend_title, legend, legend_low, legend_high)

        def fix_for_animation(*mobjects):
            self.add_fixed_in_frame_mobjects(*mobjects)
            self.remove(*mobjects)

        fix_for_animation(opt_stems, opt_labels, opt_values, opt_line)
        self.play(FadeIn(opt_labels), LaggedStart(*(GrowFromEdge(stem, DOWN) for stem in opt_stems), lag_ratio=0.10), run_time=0.85)
        self.play(Create(opt_line), FadeIn(opt_values), run_time=0.42)
        self.wait(0.24)

        self.next_slide()

        error_stems = VGroup(*(stem_2d(x, target, first_error_heights, first_error_colors[target], 3.2, 0.092) for x, target in zip(opt_positions, opt_targets)))
        error_line = chart_line(opt_positions, opt_targets, first_error_heights)
        error_values = opt_readouts(detection_errors[opt_source], first_error_heights)
        fix_for_animation(error_formula, error_name, error_grid, error_values, error_legend_title, error_legend_low, error_legend_high)
        self.play(FadeIn(error_formula, error_name), run_time=0.28)
        self.play(
            FadeOut(axis_grid, opt_values, legend_title, legend_low, legend_high),
            FadeIn(error_grid, error_values, error_legend_title, error_legend_low, error_legend_high),
            Transform(opt_stems, error_stems), Transform(opt_line, error_line),
            Transform(legend, error_legend),
            run_time=0.90,
        )
        self.wait(0.30)

        self.next_slide()

        new_opt_stems = VGroup(*(stem_2d(test_positions[target], target, first_error_heights, first_error_colors[target], 2.2, 0.054) for target in opt_targets))
        other_stems = VGroup(*(stem_2d(x, target, first_error_heights, first_error_colors[target], 2.2, 0.054) for target, x in enumerate(test_positions) if target not in opt_targets))
        all_line = chart_line(test_positions, range(count), first_error_heights)
        all_labels = VGroup(*(
            Text(model.upper(), font_size=12, font=FONT, color=MUTED_COLOR)
            .rotate(90 * DEGREES).move_to((x, -1.94, 0), aligned_edge=UP)
            for model, x in zip(GENERATORS, test_positions)
        ))
        fix_for_animation(all_heading, other_stems, all_labels, all_line)
        self.play(FadeOut(opt_labels, error_values, opt_heading, opt_line, error_formula, error_name), FadeIn(all_heading), Transform(opt_stems, new_opt_stems), run_time=0.56)
        self.play(FadeIn(all_labels), LaggedStart(*(GrowFromEdge(stem, DOWN) for stem in other_stems), lag_ratio=0.027), run_time=1.12)
        self.play(Create(all_line), run_time=0.60)
        self.wait(0.22)

        self.next_slide()
        self.remove_fixed_in_frame_mobjects(slide_number)
        self.remove(slide_number)
        slide_number_2 = Text("26", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add_fixed_in_frame_mobjects(slide_number_2)

        def score_point(source, target):
            return (test_positions[target], row_depths[source], error_heights[source, target])

        def marker_3d(point, radius, color):
            marker = Dot(point, radius=radius, color=color, shade_in_3d=True)
            self.camera.add_fixed_orientation_mobjects(marker)
            return marker

        def stem_row(source):
            row = VGroup()
            for target in range(count):
                x, y, z = score_point(source, target)
                color = metric_color(detection_errors[source, target], error_gradient)
                pole = Line((x, y, 0), (x, y, z), color=color, stroke_width=2.1, shade_in_3d=True)
                row.add(pole, marker_3d((x, y, z), 0.047, color))
            return row

        def row_line(source, color, stroke_width=2.0, stroke_opacity=0.82):
            return VGroup(*(
                Line(score_point(source, target), score_point(source, target + 1),
                     color=color, stroke_width=stroke_width, stroke_opacity=stroke_opacity, shade_in_3d=True)
                for target in range(count - 1)
            ))

        floor_left, floor_right = test_positions[0] - 0.13, test_positions[-1] + 0.13
        floor_front, floor_back = floor_left, floor_right
        pair_offset = np.array((0, -1.15, 0))
        second_preview_depth = row_depths[second_source] + pair_offset[1]
        pair_front = second_preview_depth - 0.12

        def chart_floor(front, back):
            return VMobject(
                stroke_color="#56646C", stroke_width=1.35, stroke_opacity=0.55, shade_in_3d=True,
            ).set_points_as_corners([(floor_left, back, 0), (floor_left, front, 0), (floor_right, front, 0)])

        floor = chart_floor(pair_front, row_depths[opt_source] + 0.12)
        opt_row = stem_row(opt_source)
        second_row = stem_row(second_source).shift(pair_offset)
        opt_row_line = row_line(opt_source, opt_line_color)
        second_row_line = row_line(second_source, pythia_line_color).shift(pair_offset)
        fix_for_animation(second_heading, pair_target_axis_label, source_axis_label)
        self.play(FadeOut(error_grid, all_labels, target_label, all_heading, all_line), FadeIn(second_heading), run_time=0.28)
        self.remove(opt_stems, other_stems, *opt_stems, *other_stems)
        self.add(floor, opt_row, opt_row_line)
        self.move_camera(phi=73 * DEGREES, theta=-99 * DEGREES, zoom=0.76, frame_center=(0, 0, 1.38), run_time=1.12)
        self.camera.reset_rotation_matrix()

        def floor_label_position(x, y, dx=0, dy=0, height=0):
            screen_x, screen_y, _ = self.camera.project_point(np.array((x, y, height)))
            return (screen_x + dx, screen_y + dy, 0)

        def test_labels_at(depth, angle=90 * DEGREES, aligned_edge=UP, height=0):
            return VGroup(*(
                Text(model.upper(), font_size=10, font=FONT, color=MUTED_COLOR)
                .rotate(angle).move_to(floor_label_position(x, depth, dy=-0.10, height=height), aligned_edge=aligned_edge)
                for model, x in zip(GENERATORS, test_positions)
            ))

        test_axis_names = test_labels_at(pair_front)
        pair_source_axis_names = VGroup(
            Text("OPT-125M", font_size=13, font=FONT, color=opt_line_color)
            .move_to(floor_label_position(floor_left, row_depths[opt_source], dx=-0.13), aligned_edge=RIGHT),
            Text("Pythia-160M", font_size=13, font=FONT, color=pythia_line_color)
            .move_to(floor_label_position(floor_left, second_preview_depth, dx=-0.13), aligned_edge=RIGHT),
        )
        fix_for_animation(test_axis_names, pair_source_axis_names)
        self.play(
            FadeIn(second_row, second_row_line, shift=0.10 * IN),
            opt_row.animate.set_opacity(0.20),
            opt_row_line.animate.set_stroke(opacity=0.24),
            FadeIn(pair_target_axis_label, source_axis_label, test_axis_names, pair_source_axis_names),
            run_time=0.50,
        )
        self.wait(0.20)

        self.next_slide()

        def source_labels():
            return VGroup(*(
                Text(GENERATORS[source].upper(), font_size=11, font=FONT, color=MUTED_COLOR)
                .move_to(floor_label_position(floor_left, row_depths[source], dx=-0.13), aligned_edge=RIGHT)
                for source in (0, 7, 15, 21, 29, 35, 42)
            ))

        source_axis_names = source_labels()

        surface_trace_opacity = 0.40
        surface_trace_style = dict(color="#47273F", stroke_width=0.85, stroke_opacity=surface_trace_opacity)

        def surface_annotation(mark):
            # Bias depth sorting toward the viewer while keeping measured coordinates.
            mark.z_index_group = VectorizedPoint(mark.get_center() + 0.19 * DOWN)
            return mark

        def surface_strip(source):
            faces = VGroup()
            for target in range(count - 1):
                corners = ((source, target), (source, target + 1), (source + 1, target + 1), (source + 1, target))
                points = [score_point(i, j) for i, j in corners]
                face_error = sum(detection_errors[i, j] for i, j in corners) / len(corners)
                color = metric_color(face_error, error_gradient)
                faces.add(Polygon(
                    *points, fill_color=color, fill_opacity=1,
                    stroke_color=color, stroke_width=0.60, shade_in_3d=True,
                ))
            point_rows = (0, 1) if source == 0 else (source + 1,)
            lines = VGroup(*(
                surface_annotation(link)
                for row in point_rows
                for link in row_line(row, **surface_trace_style)
            ))
            lines.add(*(
                surface_annotation(Line(
                    score_point(source, target), score_point(source + 1, target),
                    shade_in_3d=True, **surface_trace_style,
                ))
                for target in range(count)
            ))
            dots = VGroup(*(
                surface_annotation(marker_3d(score_point(row, target), 0.015, "#47273F"))
                for row in point_rows for target in range(count)
            ))
            return VGroup(faces, lines, dots)

        def set_strip_opacity(strip, opacity):
            faces, lines, dots = strip
            faces.set_opacity(opacity)
            lines.set_stroke(opacity=opacity * surface_trace_opacity)
            dots.set_fill(opacity=opacity)

        strips = [surface_strip(source) for source in range(count - 1)]
        trace_rows = np.array([
            [score_point(source, target) for target in range(count)]
            for source in range(count)
        ])
        sweep_trace = VMobject(stroke_color="#FFFFFF", stroke_width=3.0).set_points_as_corners(trace_rows[0])

        fix_for_animation(surface_heading, source_axis_names)
        self.play(
            FadeOut(second_heading, pair_source_axis_names, opt_row, second_row, opt_row_line, second_row_line),
            FadeIn(surface_heading, sweep_trace),
            Transform(floor, chart_floor(floor_front, floor_back)),
            Transform(test_axis_names, test_labels_at(floor_front)),
            Transform(pair_target_axis_label, target_axis_label),
            run_time=0.68,
        )
        self.remove(sweep_trace)

        wave = VGroup()
        active_strip = None

        def update_wave(group, alpha):
            nonlocal active_strip
            progress = alpha * len(strips)
            stage = min(int(progress), len(strips))
            next_strip = strips[stage] if stage < len(strips) else None
            if active_strip is not None and active_strip is not next_strip:
                set_strip_opacity(active_strip, 1)
            active_strip = next_strip

            if active_strip is None:
                sweep_trace.set_points_as_corners(trace_rows[-1])
                group.submobjects = [*strips, sweep_trace]
                return

            phase = progress - stage
            sweep_trace.set_points_as_corners((1 - phase) * trace_rows[stage] + phase * trace_rows[stage + 1])
            set_strip_opacity(active_strip, smooth(phase))
            group.submobjects = [*strips[:stage], active_strip, sweep_trace]

        self.play(UpdateFromAlphaFunc(wave, update_wave, rate_func=linear), run_time=5.40)
        wave.remove(sweep_trace)
        self.add(sweep_trace)
        self.play(FadeOut(sweep_trace), FadeIn(source_axis_names), run_time=0.40)

        self.move_camera(
            phi=45 * DEGREES, theta=-78 * DEGREES, zoom=0.56, frame_center=(0, 0, 0.45),
            added_anims=[FadeOut(floor, surface_heading, pair_target_axis_label, source_axis_label, test_axis_names, source_axis_names)],
            run_time=2.04,
        )
        self.camera.reset_rotation_matrix()

        top_heading = Text("43 × 43\ngenerator pairs", font_size=18, font=FONT, color=TEXT_COLOR).move_to((6.30, 2.49, 0), aligned_edge=UP + RIGHT)
        top_source_title = Text("Training generator", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, 2.49, 0), aligned_edge=LEFT)
        top_target_title = Text("Test generator", font_size=18, font=FONT, color=MUTED_COLOR).move_to((3.11, -3.38, 0))
        target_rail_height = max(0, min(error_heights[-1]) - 0.18)
        top_axes = VGroup(
            Line(floor_label_position(floor_left, floor_back), floor_label_position(floor_left, row_depths[-1]),
                 color="#56646C", stroke_width=1.35, stroke_opacity=0.55),
            Line(floor_label_position(floor_left, floor_front, height=target_rail_height),
                 floor_label_position(floor_right, floor_front, height=target_rail_height),
                 color="#56646C", stroke_width=1.35, stroke_opacity=0.55),
        )
        top_target_names = test_labels_at(floor_front, angle=53 * DEGREES, aligned_edge=UP + RIGHT, height=target_rail_height)
        top_source_names = VGroup(*(
            Text(model.upper(), font_size=10, font=FONT, color=MUTED_COLOR)
            for model in GENERATORS
        ))
        source_label_indent = max(label.width for label in top_source_names) + 0.12
        source_leaders = VGroup()
        for source, label in enumerate(top_source_names):
            anchor = np.array(floor_label_position(floor_left, row_depths[source]))
            gap = 0.13 + (source % 2) * source_label_indent
            if source == count - 1:
                gap += 0.60
            label.move_to(anchor - gap * RIGHT, aligned_edge=RIGHT)
            leader_end = anchor - (0.32 * RIGHT if source >= count - 2 else ORIGIN)
            source_leaders.add(Line(
                label.get_right() + 0.04 * RIGHT, leader_end,
                color="#93989D", stroke_width=0.7, stroke_opacity=0.38,
            ))
        fix_for_animation(top_axes, top_heading, top_source_title, top_target_title, top_target_names, top_source_names, source_leaders)
        self.play(FadeIn(top_axes, top_heading, top_target_title, top_source_title, top_target_names, top_source_names, source_leaders), run_time=0.52)
        self.wait(1.0)

        self.next_slide()
        self.remove_fixed_in_frame_mobjects(slide_number_2)
        self.remove(slide_number_2)
        slide_number_3 = Text("27", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add_fixed_in_frame_mobjects(slide_number_3)

        all_models = frozenset(range(count))
        gpt2_targets = {index for index, name in enumerate(GENERATORS) if name.startswith("gpt2")}
        llama_targets = {index for index, name in enumerate(GENERATORS) if name.startswith("llama-")}
        family_band_radius = 0.82
        small_last = GENERATORS.index("pythia-6.9b")
        small_models = frozenset(range(small_last + 1))
        large_models = all_models - small_models

        def selection_boundaries(*model_groups):
            return {
                index for index in range(count - 1)
                if any((index in group) != (index + 1 in group) for group in model_groups)
            }

        def cell_parts(index, boundaries):
            if index in boundaries:
                return ((index, 0, 0.5), (index + 1, 0.5, 1))
            return ((index, 0, 1),)

        def cell_point(vertices, row_fraction, column_fraction):
            left = (1 - row_fraction) * vertices[0, 0] + row_fraction * vertices[1, 0]
            right = (1 - row_fraction) * vertices[0, 1] + row_fraction * vertices[1, 1]
            return (1 - column_fraction) * left + column_fraction * right

        row_boundaries = selection_boundaries(small_models)
        column_cuts = [{0.0, 1.0} for _ in range(count - 1)]
        for target in selection_boundaries(small_models):
            column_cuts[target].add(0.5)
        for family in (gpt2_targets, llama_targets):
            for target in selection_boundaries(family):
                cut = family_band_radius if target in family else 1 - family_band_radius
                column_cuts[target].add(cut)

        focus_faces = VGroup()
        face_positions = []
        face_colors = []
        # Split only the faces that straddle a selection boundary.
        for source, strip in enumerate(strips):
            faces = strip[0]
            for target, face in enumerate(faces):
                normal_color = face.get_fill_color()
                cuts = sorted(column_cuts[target])
                if source not in row_boundaries and len(cuts) == 2:
                    focus_faces.add(face)
                    face_positions.append((source, target + 0.5))
                    face_colors.append(normal_color)
                    continue
                vertices = trace_rows[source:source + 2, target:target + 2]
                for row_index, back, front in cell_parts(source, row_boundaries):
                    for left, right in zip(cuts, cuts[1:]):
                        points = [cell_point(vertices, r, c) for r, c in ((back, left), (back, right), (front, right), (front, left))]
                        focus_faces.add(Polygon(
                            *points, fill_color=normal_color, fill_opacity=1,
                            stroke_color=normal_color, stroke_width=0.60, shade_in_3d=True,
                        ))
                        face_positions.append((row_index, target + (left + right) / 2))
                        face_colors.append(normal_color)
            strip.remove(faces)

        muted_surface = ManimColor("#16131C")
        faded_face_colors = [interpolate_color(muted_surface, color, 0.28) for color in face_colors]
        visible_faces = [True] * len(face_positions)
        active_caption = top_heading
        axis_text_color = ManimColor(MUTED_COLOR)
        active_label_color = ManimColor("#FFF0D0")
        faded_label_color = ManimColor("#797781")
        # Animate a tracker so Cairo redraws the mesh without copying it.
        highlight_tracker = ValueTracker()
        self.remove(wave, top_source_names, top_target_names)
        self.add(highlight_tracker, VGroup(focus_faces, wave, top_source_names, top_target_names))

        def highlight_animation(training, testing, test_band_radius=0.5):
            nonlocal visible_faces
            selected = [
                source in training and any(abs(position - target) <= test_band_radius for target in testing)
                for source, position in face_positions
            ]
            changes = [
                (face, normal if was_visible else faded, normal if show else faded)
                for face, normal, faded, was_visible, show in zip(focus_faces, face_colors, faded_face_colors, visible_faces, selected)
                if was_visible != show
            ]
            label_changes = []
            for labels, model_indices in ((top_source_names, training), (top_target_names, testing)):
                for index, label in enumerate(labels):
                    color = axis_text_color
                    if model_indices != all_models:
                        color = active_label_color if index in model_indices else faded_label_color
                    label_changes.append((label, label.get_color(), color))

            def paint_highlight(_tracker, alpha):
                for face, before, after in changes:
                    color = interpolate_color(before, after, alpha)
                    face.set_fill(color=color).set_stroke(color=color)
                for label, before, after in label_changes:
                    label.set_color(interpolate_color(before, after, alpha))

            visible_faces = selected
            return UpdateFromAlphaFunc(highlight_tracker, paint_highlight)

        def highlight_area(caption, training, testing, test_band_radius=0.5):
            nonlocal active_caption
            fix_for_animation(caption)
            self.play(highlight_animation(training, testing, test_band_radius), FadeOut(active_caption), FadeIn(caption), run_time=0.62)
            active_caption = caption
            self.wait(0.35)

        gpt2_focus = Text("GPT-2 is\nharder to detect", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, 2.45, 0), aligned_edge=UL)
        highlight_area(gpt2_focus, all_models, gpt2_targets, test_band_radius=family_band_radius)

        self.next_slide()

        llama_focus = Text("LLaMA and LLaMA 2\ntest generators", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, 2.45, 0), aligned_edge=UL)
        highlight_area(llama_focus, all_models, llama_targets, test_band_radius=family_band_radius)

        self.next_slide()

        small_small_focus = Text("Train on small\nTest on small", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, 2.45, 0), aligned_edge=UL)
        highlight_area(small_small_focus, small_models, small_models)

        self.next_slide()

        small_large_focus = Text("Train on Small\nTest on Large", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, 2.45, 0), aligned_edge=UL)
        highlight_area(small_large_focus, small_models, large_models)

        self.next_slide()

        large_focus = Text("Train on large\n\nBest perf. on large\n\nLoss of perf. on small", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, 2.45, 0), aligned_edge=UL)
        highlight_area(large_focus, large_models, all_models)

        self.next_slide()
        common_crawl_note = Text("All trained on\nCommonCrawl", font_size=21, font=FONT, weight=BOLD, color=ACCENT).move_to((4.25, 0.86, 0), aligned_edge=UL)
        fix_for_animation(common_crawl_note)
        self.play(highlight_animation(all_models, all_models), FadeIn(common_crawl_note), run_time=0.62)
        self.wait(0.25)
