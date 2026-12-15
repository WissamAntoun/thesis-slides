"""Model-size classification from generated text, Chapter 5."""

from manim import (
    BOLD, LEFT, RIGHT, UL, Create, FadeIn, FadeOut, Line, ManimColor,
    Rectangle, RoundedRectangle, Text, VGroup, interpolate_color,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import part_one_marker


SIZE_BINS = ("<1B", "1–5B", "5–10B", "10–20B", "20–50B", ">50B")
# Rows are true size bins and columns are predicted bins, as printed in Figure 5.8b.
SIZE_CONFUSION = (
    (19, 10, 15, 45, 8, 0),
    (9, 25, 15, 42, 7, 0),
    (3, 8, 13, 49, 23, 1),
    (2, 5, 9, 50, 31, 1),
    (0, 0, 1, 24, 55, 17),
    (0, 0, 0, 3, 35, 60),
)


class part_one_model_size_attribution(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("31", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Can we estimate model size from text?", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        inputs = Text("Generated passages", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 1.90, 0), aligned_edge=LEFT)
        classifier = Text("DeBERTaV3-base classifier", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.98, 0), aligned_edge=LEFT)
        data_split = Text("49,600 train · 12,400 held out", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.56, 0), aligned_edge=LEFT)
        bin_heading = Text("Predict one of six size bins", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((3.20, 1.90, 0))

        bin_positions = ((1.10, 0.90), (3.20, 0.90), (5.30, 0.90), (1.10, -0.06), (3.20, -0.06), (5.30, -0.06))
        bin_tiles = VGroup(*(
            VGroup(
                RoundedRectangle(width=1.90, height=0.76, corner_radius=0.10, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((x, y, 0)),
                Text(size, font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((x, y, 0)),
            )
            for size, (x, y) in zip(SIZE_BINS, bin_positions)
        ))

        self.add(title, title_rule, part_one_marker())
        self.play(FadeIn(inputs, classifier, data_split), run_time=0.38)
        self.play(FadeIn(bin_heading, bin_tiles), run_time=0.46)
        self.wait(0.25)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("32", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        score = Text("38%", font_size=68, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -0.48, 0), aligned_edge=LEFT)
        metric = Text("F1 across six size bins", font_size=23, font=FONT, color=TEXT_COLOR).move_to((-6.30, -1.24, 0), aligned_edge=LEFT)
        result = Text("The two largest bins were easiest", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -2.22, 0), aligned_edge=LEFT)
        interpretation = Text("Output quality may be one cue", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, -2.70, 0), aligned_edge=LEFT)
        predicted_axis = Text("Predicted size", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((3.20, 2.30, 0))
        true_axis = Text("True size", font_size=18, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0.18, 1.78, 0), aligned_edge=RIGHT)
        figure_note = Text("Confusion Matrix · five-seed average", font_size=16, font=FONT, color=MUTED_COLOR).move_to((2.638, -2.91, 0))
        largest_outline = Rectangle(width=1.92, height=1.30, stroke_color="#F3A064", stroke_width=2.8).move_to((5.12, -1.78, 0))

        columns = (0.80, 1.76, 2.72, 3.68, 4.64, 5.60)
        rows = (1.15, 0.50, -0.15, -0.80, -1.45, -2.10)
        column_labels = VGroup(*(
            Text(size, font_size=17, font=FONT, color=MUTED_COLOR).move_to((x, 1.78, 0))
            for size, x in zip(SIZE_BINS, columns)
        ))
        row_labels = VGroup(*(
            Text(size, font_size=17, font=FONT, color=MUTED_COLOR).move_to((0.18, y, 0), aligned_edge=RIGHT)
            for size, y in zip(SIZE_BINS, rows)
        ))

        cells = {}
        low_color = ManimColor("#20182D")
        high_color = ManimColor(ACCENT)
        for row_index, (values, y) in enumerate(zip(SIZE_CONFUSION, rows)):
            for column_index, (value, x) in enumerate(zip(values, columns)):
                color = interpolate_color(low_color, high_color, value / 60)
                tile = Rectangle(width=0.92, height=0.61, stroke_width=0, fill_color=color, fill_opacity=1).move_to((x, y, 0))
                number = Text(str(value), font_size=19, font=FONT, weight=BOLD, color="#121A17" if value >= 40 else TEXT_COLOR).move_to((x, y, 0))
                cells[row_index, column_index] = VGroup(tile, number)

        self.play(FadeOut(bin_heading, bin_tiles), run_time=0.23)
        self.play(
            FadeIn(score, metric, predicted_axis, true_axis, figure_note),
            FadeIn(VGroup(*cells.values()), column_labels, row_labels),
            run_time=0.48,
        )
        self.wait(0.25)

        self.next_slide()

        self.play(
            *(cell.animate.set_opacity(0.50) for (row, column), cell in cells.items() if row < 4 or column < 4),
            Create(largest_outline),
            *(label.animate.set_color("#F3A064") for label in (*column_labels[4:], *row_labels[4:])),
            FadeIn(result, interpretation),
            run_time=0.52,
        )
        self.wait(0.30)

        self.next_slide()

        confusion_result = Text("10–20B is the most common wrong bin", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"10–20B": "#F3A064"}).move_to((-6.30, -2.14, 0), aligned_edge=LEFT)
        target_bin = SIZE_BINS.index("10–20B")
        upper_errors = {(row, column) for row, column in cells if column > row and SIZE_CONFUSION[row][column] >= 10}
        error_outlines = VGroup(*(
            Rectangle(width=0.92, height=0.61, stroke_color="#F3A064", stroke_width=3.0 if column == target_bin else 2.0).move_to((columns[column], rows[row], 0))
            for row, column in cells
            if (row, column) in upper_errors
        ))
        self.play(FadeOut(largest_outline, result, interpretation), run_time=0.22)
        self.play(
            *(cell.animate.set_opacity(1 if position in upper_errors else 0.50) for position, cell in cells.items()),
            *(label.animate.set_color(MUTED_COLOR) for label in (*column_labels[4:], *row_labels[4:])),
            column_labels[target_bin].animate.set_color("#F3A064"),
            Create(error_outlines),
            FadeIn(confusion_result),
            run_time=0.55,
        )
        self.wait(0.30)
