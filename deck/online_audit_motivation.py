"""Motivations for auditing online content.

Conversation illustration prompt for the built-in ImageGen tool:
Use case: style-transfer.
Edit target: the attached human-and-robot laptop illustration.
Redraw it entirely as cheerful flat 2D clip art for a black slide: playful rounded shapes, confident medium-weight outlines, solid color fills, simple expressions, and clear cartoon silhouettes. Give the human a warm coral sweater and a relaxed smile. Give the friendly mint-green toy robot a simple rounded rectangle head, a small antenna and dot eyes. Use a little warm pale cream and soft teal for contrast. The figures should look like a matched set of lively editorial stickers.
Keep the horizontal composition and relative positions from the reference: the human is on the far left facing right at a laptop, and the robot is on the far right facing left at a different laptop. Both figures are seated waist-up, with their heads at similar heights. Leave the space between them mostly empty for animated reply cards and some air above each head for separately drawn message bubbles. Keep both laptops fully legible as simple shapes.
Output: wide 3:2 transparent PNG for a dark-background presentation. Clean alpha cutout, no backdrops or floor, no gradients, 3D, photographic texture, dramatic lighting, text, interface panels, or speech bubbles.

Robot expression edit prompt for the built-in ImageGen tool:
Use case: precise-object-edit. Edit the attached flat clip art for a black presentation slide. Change only the mint-green robot’s facial expression on the right, inside its cream face panel. Replace its round friendly eyes and small smile with clearly readable narrowed eyes, bold inward-slanting brows, and a crooked, mischievous smirk. It should look a little scheming in a playful cartoon way. Preserve the robot’s mint shell, cream face panel, antenna, pose, laptop, and all their positions. Preserve the entire human character and laptop on the left, the wide 3:2 framing, flat outlined clip-art style, palette, and a genuinely transparent alpha background. No text or added objects.
"""

from pathlib import Path

from manim import (
    BOLD, DOWN, LEFT, UL, UP, Create, FadeIn, FadeOut, ImageMobject, LaggedStart,
    Line, Polygon, RoundedRectangle, Text, Transform, VGroup,
)

from common import ACCENT, Deck, FONT, MUTED_COLOR, TEXT_COLOR
from slides import article_stack, part_one_marker


class part_one_online_audit_motivation(Deck):
    def construct(self):
        self.next_slide()

        title = Text("Why audit online content?", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        pretraining_heading = Text("Clean pretraining data", font_size=27, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 2.24, 0))
        collapse_note = Text("Reduce the risk of model collapse", font_size=19, font=FONT, color=MUTED_COLOR).move_to((0, 1.77, 0))
        pages = article_stack(page_count=32)
        for index, page in enumerate(pages):
            row, column = divmod(index, 8)
            page.scale(0.35).move_to((-5.18 + 1.48 * column, 0.88 - 1.16 * row, 0))

        self.add(title, title_rule, part_one_marker())
        self.play(FadeIn(pretraining_heading, collapse_note), run_time=0.35)
        self.play(LaggedStart(*(FadeIn(page, shift=UP * 0.18) for page in pages), lag_ratio=0.038), run_time=1.08)
        self.wait(0.30)

        self.next_slide()

        review_label = Text("Flag and review suspected AI-generated pages", font_size=19, font=FONT, weight=BOLD, color="#F3A064").move_to((0, -3.48, 0))
        flagged_batches = ((2, 9, 15), (4, 18, 24), (12, 20, 29))
        self.play(FadeIn(review_label), run_time=0.31)
        for batch in flagged_batches:
            marks = []
            for index in batch:
                flagged = pages[index].copy()
                flagged[0].set_fill("#F7BE91").set_stroke("#F3A064")
                flagged[1:].set_fill("#A95E36")
                marks.append(Transform(pages[index], flagged))
            self.play(LaggedStart(*marks, lag_ratio=0.16), run_time=0.50)
            self.wait(0.13)
            self.play(LaggedStart(*(FadeOut(pages[index], shift=DOWN * 0.26, scale=0.87) for index in batch), lag_ratio=0.14), run_time=0.45)
        self.wait(0.25)

        self.next_slide()

        divider = Line((0, 2.50, 0), (0, -3.38, 0), color=MUTED_COLOR, stroke_width=1.5, stroke_opacity=0.45)
        web_heading = Text("Is the dead internet theory real?", font_size=27, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0.42, 2.24, 0), aligned_edge=LEFT)
        scene = ImageMobject(str(Path(__file__).resolve().parent / "online-audit-conversation.png")).set(width=6.30).move_to((3.37, -1.12, 0))
        flagged_indices = {index for batch in flagged_batches for index in batch}
        page_moves = []
        for index, page in enumerate(page for i, page in enumerate(pages) if i not in flagged_indices):
            row, column = divmod(index, 6)
            page_moves.append(page.animate.scale(0.88).move_to((-5.83 + 0.99 * column, 0.79 - 1.04 * row, 0)))
        self.play(
            *page_moves,
            pretraining_heading.animate.move_to((-6.30, 2.24, 0), aligned_edge=LEFT),
            collapse_note.animate.move_to((-6.30, 1.77, 0), aligned_edge=LEFT),
            Create(divider), FadeOut(review_label),
            run_time=0.82,
        )
        self.play(FadeIn(web_heading, scene), run_time=0.55)

        post_tail = Polygon((1.22, 0.48, 0), (1.60, 0.48, 0), (1.41, 0.22, 0), stroke_width=0, fill_color="#202125", fill_opacity=1)
        post_box = RoundedRectangle(width=3.18, height=1.40, corner_radius=0.13, stroke_color="#695648", stroke_width=1.4, fill_color="#202125", fill_opacity=1).move_to((2.02, 1.14, 0))
        post_author = Text("Human post", font_size=14, font=FONT, weight=BOLD, color="#F7BE91").move_to((0.62, 1.60, 0), aligned_edge=LEFT)
        post = Text("I finally finished my thesis.", font_size=17, font=FONT, color=TEXT_COLOR).move_to((0.62, 1.08, 0), aligned_edge=LEFT)
        human_post = VGroup(post_tail, post_box, post_author, post)
        self.play(FadeIn(human_post, shift=UP * 0.16), run_time=0.45)
        self.wait(0.30)

        self.next_slide()

        bot_tail = Polygon((5.15, 0.65, 0), (5.49, 0.65, 0), (5.50, 0.37, 0), stroke_width=0, fill_color="#142721", fill_opacity=1)
        bot_box = RoundedRectangle(width=2.63, height=1.16, corner_radius=0.13, stroke_color="#426359", stroke_width=1.4, fill_color="#142721", fill_opacity=1).move_to((5.00, 1.21, 0))
        bot_author = Text("Bot reply", font_size=14, font=FONT, weight=BOLD, color=ACCENT).move_to((3.86, 1.57, 0), aligned_edge=LEFT)
        bot_reply = Text("Reviewer 2 has entered\nthe chat.", font_size=15, line_spacing=0.65, font=FONT, color=TEXT_COLOR).move_to((3.86, 1.34, 0), aligned_edge=UL)
        self.play(FadeIn(bot_tail, bot_box, bot_author, bot_reply, shift=UP * 0.14), run_time=0.47)
        self.wait(0.27)

        reply_one = Text("Did you try five more seeds?", font_size=13, font=FONT, color=TEXT_COLOR).move_to((3.40, -0.02, 0))
        reply_two = Text("Mid thesis tbh.", font_size=14, font=FONT, color=TEXT_COLOR).move_to((3.33, -0.46, 0))
        reply_three = Text("Ratio + needs citations.", font_size=14, font=FONT, color=TEXT_COLOR).move_to((3.42, -0.89, 0))
        reply_four = Text("ThesisCoin to the moon!", font_size=14, font=FONT, color=TEXT_COLOR).move_to((3.47, -1.33, 0))
        reply_five = Text("DM me for crypto tips.", font_size=14, font=FONT, color=TEXT_COLOR).move_to((3.67, -1.77, 0))
        reply_six = Text("Sponsored · Thesis in 7 days", font_size=13, font=FONT, color=TEXT_COLOR).move_to((4.13, -2.21, 0))
        reply_seven = Text("Only 47 minor revisions.", font_size=14, font=FONT, color=TEXT_COLOR).move_to((4.48, -2.65, 0))
        reply_cards = VGroup(*(
            VGroup(
                RoundedRectangle(width=2.57, height=0.57, corner_radius=0.09, stroke_color="#527862", stroke_width=1.35, fill_color="#172D26", fill_opacity=1).move_to(reply),
                reply,
            )
            for reply in (reply_one, reply_two, reply_three, reply_four, reply_five, reply_six, reply_seven)
        ))
        self.play(LaggedStart(*(FadeIn(card, shift=LEFT * 0.32 + UP * 0.12) for card in reply_cards), lag_ratio=0.22), run_time=1.75)
        self.wait(0.42)
