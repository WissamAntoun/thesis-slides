"""The three Gaperon pretraining runs."""

from manim import (
    BOLD,
    LEFT,
    UL,
    UR,
    Arrow,
    Circle,
    Create,
    Difference,
    FadeIn,
    FadeOut,
    GrowArrow,
    GrowFromCenter,
    ImageMobject,
    LaggedStart,
    Line,
    Rectangle,
    RoundedRectangle,
    Text,
)

from common import ACCENT, BACKGROUND, Deck, FONT, MUTED_COLOR, TEXT_COLOR


class part_two_gaperon_pretraining(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("44", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Pretraining Gaperon", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        gaperon_logo = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "Smiling AI Cheese Mascot Logo.png")).set(width=2.24).move_to((-1.68, 1.72, 0))
        team_title = Text("The training team", font_size=28, font=FONT, weight=BOLD, color=ACCENT).move_to((-0.57, 1.72, 0), aligned_edge=LEFT)
        nathan_circle = Circle(radius=0.94, stroke_color="#547B68", stroke_width=1.4, fill_color="#14251E", fill_opacity=1).move_to((-4.08, -0.36, 0))
        nathan_portrait = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "nathan-godey-cutout.png")).set(height=2.08).move_to((-4.08, -0.36, 0))
        nathan_mask = Difference(
            Rectangle(width=2.14, height=2.14).move_to((-4.08, -0.36, 0)), nathan_circle,
            stroke_width=0, fill_color=BACKGROUND, fill_opacity=1,
        ).set_z_index(2)
        nathan_name = Text("Nathan Godey", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.08, -1.77, 0))
        wissam_circle = Circle(radius=0.94, stroke_color="#547B68", stroke_width=1.4, fill_color="#14251E", fill_opacity=1).move_to((0, -0.36, 0))
        wissam_portrait = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "wissam-antoun-cutout.png")).set(height=2.08).move_to((0, -0.36, 0))
        wissam_mask = Difference(
            Rectangle(width=2.14, height=2.14).move_to((0, -0.36, 0)), wissam_circle,
            stroke_width=0, fill_color=BACKGROUND, fill_opacity=1,
        ).set_z_index(2)
        wissam_name = Text("Wissam Antoun", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -1.77, 0))
        rian_circle = Circle(radius=0.94, stroke_color="#547B68", stroke_width=1.4, fill_color="#14251E", fill_opacity=1).move_to((4.08, -0.36, 0))
        rian_portrait = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "rian-touchent-cutout.png")).set(height=2.08).move_to((4.08, -0.36, 0))
        rian_mask = Difference(
            Rectangle(width=2.14, height=2.14).move_to((4.08, -0.36, 0)), rian_circle,
            stroke_width=0, fill_color=BACKGROUND, fill_opacity=1,
        ).set_z_index(2)
        rian_name = Text("Rian Touchent-Saad", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.08, -1.77, 0))
        bawden_name = Text("Rachel Bawden", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((-5.09, -2.57, 0))
        clergerie_name = Text("Éric Villemonte de la Clergerie", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((-1.15, -2.57, 0))
        sagot_name = Text("Benoît Sagot", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((2.60, -2.57, 0))
        seddah_name = Text("Djamé Seddah", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((5.17, -2.57, 0))

        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(part_marker)
        self.play(FadeIn(title, divider, gaperon_logo, team_title), run_time=0.34)
        self.add(nathan_mask, wissam_mask, rian_mask)
        self.play(LaggedStart(
            FadeIn(nathan_circle, nathan_portrait, nathan_name),
            FadeIn(wissam_circle, wissam_portrait, wissam_name),
            FadeIn(rian_circle, rian_portrait, rian_name),
            lag_ratio=0.20,
        ), run_time=0.76)
        self.play(FadeIn(bawden_name, clergerie_name, sagot_name, seddah_name), run_time=0.28)
        self.wait(0.28)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("45", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        data_box = RoundedRectangle(width=5.28, height=1.38, corner_radius=0.16, stroke_color="#547B68", stroke_width=1.8, fill_color="#14251E", fill_opacity=1).move_to((0, 1.60, 0))
        data_title = Text("Pretraining data", font_size=27, font=FONT, weight=BOLD, color=ACCENT).move_to((0, 1.82, 0))
        data_mix = Text("English · French · Code", font_size=21, font=FONT, color=TEXT_COLOR).move_to((0, 1.32, 0))

        self.play(
            FadeOut(
                team_title, gaperon_logo, nathan_circle, nathan_portrait, nathan_name,
                wissam_circle, wissam_portrait, wissam_name, rian_circle, rian_portrait, rian_name,
                bawden_name, clergerie_name, sagot_name, seddah_name,
            ),
            run_time=0.42,
        )
        self.remove(nathan_mask, wissam_mask, rian_mask)
        self.play(FadeIn(data_box, data_title, data_mix), run_time=0.42)
        self.wait(0.28)

        self.next_slide()
        self.remove(slide_number_2)
        slide_number_3 = Text("46", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_3)

        stem = Line((0, 0.91, 0), (0, 0.42, 0), color=ACCENT, stroke_width=2.2)
        branch = Line((-4.23, 0.42, 0), (4.23, 0.42, 0), color=ACCENT, stroke_width=2.2)
        parallel_label = Text("Trained in parallel", font_size=19, font=FONT, weight=BOLD, color=ACCENT).move_to((0.27, 0.65, 0), aligned_edge=LEFT)
        small_arrow = Arrow((-4.23, 0.42, 0), (-4.23, -0.18, 0), buff=0, color=ACCENT, stroke_width=2.2, max_tip_length_to_length_ratio=0.23)
        medium_arrow = Arrow((0, 0.42, 0), (0, -0.18, 0), buff=0, color=ACCENT, stroke_width=2.2, max_tip_length_to_length_ratio=0.23)
        large_arrow = Arrow((4.23, 0.42, 0), (4.23, -0.18, 0), buff=0, color=ACCENT, stroke_width=2.2, max_tip_length_to_length_ratio=0.23)

        small_box = RoundedRectangle(width=3.82, height=2.70, corner_radius=0.16, stroke_color="#684935", stroke_width=1.6, fill_color="#1E1510", fill_opacity=1).move_to((-4.23, -1.60, 0))
        small_model = Text("1.5B", font_size=44, font=FONT, weight=BOLD, color="#F3A064").move_to((-4.23, -0.81, 0))
        small_site = Text("Adastra", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.23, -1.39, 0))
        small_gpus = Text("256 AMD MI250X GPUs", font_size=18, font=FONT, color="#A3D6CA").move_to((-4.23, -1.82, 0))
        small_compute = Text("168,000 GPU-hours", font_size=22, font=FONT, weight=BOLD, color="#F3A064").move_to((-4.23, -2.23, 0))
        small_training = Text("27 days · 3T tokens", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-4.23, -2.64, 0))

        medium_box = RoundedRectangle(width=3.82, height=2.70, corner_radius=0.16, stroke_color="#684935", stroke_width=1.6, fill_color="#1E1510", fill_opacity=1).move_to((0, -1.60, 0))
        medium_model = Text("8B", font_size=44, font=FONT, weight=BOLD, color="#F3A064").move_to((0, -0.81, 0))
        medium_site = Text("Jean Zay", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -1.39, 0))
        medium_gpus = Text("256 NVIDIA H100 GPUs", font_size=18, font=FONT, color="#A3D6CA").move_to((0, -1.82, 0))
        medium_compute = Text("164,000 GPU-hours", font_size=22, font=FONT, weight=BOLD, color="#F3A064").move_to((0, -2.23, 0))
        medium_training = Text("27 days · 4T tokens", font_size=17, font=FONT, color=MUTED_COLOR).move_to((0, -2.64, 0))

        large_box = RoundedRectangle(width=3.82, height=2.70, corner_radius=0.16, stroke_color="#684935", stroke_width=1.6, fill_color="#1E1510", fill_opacity=1).move_to((4.23, -1.60, 0))
        large_model = Text("24B", font_size=44, font=FONT, weight=BOLD, color="#F3A064").move_to((4.23, -0.81, 0))
        large_site = Text("Jean Zay", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.23, -1.39, 0))
        large_gpus = Text("256 NVIDIA H100 GPUs", font_size=18, font=FONT, color="#A3D6CA").move_to((4.23, -1.82, 0))
        large_compute = Text("211,000 GPU-hours", font_size=22, font=FONT, weight=BOLD, color="#F3A064").move_to((4.23, -2.23, 0))
        large_training = Text("34 days · 2T tokens", font_size=17, font=FONT, color=MUTED_COLOR).move_to((4.23, -2.64, 0))

        self.play(Create(stem), run_time=0.21)
        self.play(GrowFromCenter(branch), FadeIn(parallel_label), run_time=0.31)
        self.play(GrowArrow(small_arrow), GrowArrow(medium_arrow), GrowArrow(large_arrow), run_time=0.32)
        self.play(
            FadeIn(small_box, small_model, small_site, small_gpus, small_compute, small_training),
            FadeIn(medium_box, medium_model, medium_site, medium_gpus, medium_compute, medium_training),
            FadeIn(large_box, large_model, large_site, large_gpus, large_compute, large_training),
            run_time=0.45,
        )
        self.wait(0.35)
