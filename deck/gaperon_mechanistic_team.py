"""Introduce the team behind the Gaperon circuit studies."""

from manim import (
    BOLD, UR, Circle, Difference, FadeIn, FadeOut, ImageMobject, LaggedStart,
    Rectangle, ReplacementTransform, Text,
)

from common import ACCENT, BACKGROUND, Deck, FONT, TEXT_COLOR


class part_two_gaperon_mechanistic_team(Deck):
    def construct(self):
        self.next_slide()
        slide_number = Text("51", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text(
            "Mechanistic Interpretability of Gaperon",
            font=FONT, font_size=43, weight=BOLD, color=TEXT_COLOR,
            t2c={"Me": ACCENT, "Gaperon": ACCENT}, disable_ligatures=True,
        ).move_to((0, 0.30, 0))
        part_marker = Text("II", font_size=54, font="Times New Roman", slant="ITALIC", color=ACCENT).move_to((6.30, 3.60, 0), aligned_edge=UR)
        self.add(part_marker)
        self.play(FadeIn(title), run_time=0.45)
        self.wait(0.25)

        self.next_slide()

        team_title = Text(
            "MeGAPeron team", font=FONT, font_size=52, weight=BOLD, color=TEXT_COLOR,
            t2c={"MeGAPeron": ACCENT}, disable_ligatures=True,
        ).move_to((0, 1.65, 0))

        # Split the displayed title into glyphs so its highlighted parts can join.
        me = title[:2]
        middle = title[2:-7]
        gaperon = title[-7:]
        self.remove(title)
        self.add(me, middle, gaperon)
        self.play(FadeOut(middle), run_time=0.28)
        self.play(
            ReplacementTransform(me, team_title[:2]),
            ReplacementTransform(gaperon, team_title[2:9]),
            run_time=0.70,
        )

        wissam_circle = Circle(radius=0.94, stroke_color="#547B68", stroke_width=1.4, fill_color="#14251E", fill_opacity=1).move_to((-3.35, -0.40, 0))
        wissam_portrait = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "wissam-antoun-cutout.png")).set(height=2.08).move_to((-3.35, -0.40, 0))
        wissam_mask = Difference(
            Rectangle(width=2.40, height=2.40).move_to((-3.35, -0.40, 0)), wissam_circle,
            stroke_width=0, fill_color=BACKGROUND, fill_opacity=1,
        ).set_z_index(2)
        wissam_name = Text("Wissam Antoun", font=FONT, font_size=25, weight=BOLD, color=TEXT_COLOR).move_to((-3.35, -1.78, 0))

        theo_circle = Circle(radius=0.94, stroke_color="#547B68", stroke_width=1.4, fill_color="#14251E", fill_opacity=1).move_to((0, -0.40, 0))
        theo_portrait = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "theo-lasnier-cutout.png")).set(height=2.08).move_to((0, -0.40, 0))
        theo_mask = Difference(
            Rectangle(width=2.40, height=2.40).move_to((0, -0.40, 0)), theo_circle,
            stroke_width=0, fill_color=BACKGROUND, fill_opacity=1,
        ).set_z_index(2)
        theo_name = Text("Théo Lasnier", font=FONT, font_size=25, weight=BOLD, color=TEXT_COLOR).move_to((0, -1.78, 0))

        francis_circle = Circle(radius=0.94, stroke_color="#547B68", stroke_width=1.4, fill_color="#14251E", fill_opacity=1).move_to((3.35, -0.40, 0))
        francis_portrait = ImageMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "francis-kulumba-cutout.png")).set(height=2.08).move_to((3.35, -0.40, 0))
        francis_mask = Difference(
            Rectangle(width=2.40, height=2.40).move_to((3.35, -0.40, 0)), francis_circle,
            stroke_width=0, fill_color=BACKGROUND, fill_opacity=1,
        ).set_z_index(2)
        francis_name = Text("Francis Kulumba", font=FONT, font_size=25, weight=BOLD, color=TEXT_COLOR).move_to((3.35, -1.78, 0))
        sagot_name = Text("Benoît Sagot", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((-1.47, -2.57, 0))
        seddah_name = Text("Djamé Seddah", font=FONT, font_size=23, weight=BOLD, color=TEXT_COLOR).move_to((1.47, -2.57, 0))

        self.add(wissam_mask, theo_mask, francis_mask)
        self.play(
            FadeIn(team_title[9:]),
            LaggedStart(
                FadeIn(wissam_circle, wissam_portrait, wissam_name),
                FadeIn(theo_circle, theo_portrait, theo_name),
                FadeIn(francis_circle, francis_portrait, francis_name),
                lag_ratio=0.20,
            ),
            run_time=0.65,
        )
        self.play(FadeIn(sagot_name, seddah_name), run_time=0.28)
        self.wait(0.28)
