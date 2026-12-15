"""Slides of the deck."""

from common import *


class Title(Deck):
    def construct(self):
        slide_number = Text("1", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        slides_link = Text("Slides are available at phd.wiss.dev", font_size=22, font=FONT, color=MUTED_COLOR, t2c={"phd.wiss.dev": ACCENT}, t2w={"pdf.wiss.dev": BOLD}).move_to((-6.30, 3.18, 0), aligned_edge=LEFT)
        sorbonne = ImageMobject(str(Path(__file__).resolve().parent / "title-logo-sorbonne.png")).set(width=1.69).move_to((2.74, 3.18, 0), aligned_edge=LEFT)
        inria = ImageMobject(str(Path(__file__).resolve().parent / "title-logo-inria.png")).set(width=1.52).move_to((6.30, 3.18, 0), aligned_edge=RIGHT)

        title = Text("Defending Against the\nWeaponization of Language Models:", font_size=48, line_spacing=0.38, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 2.27, 0), aligned_edge=UL)
        subtitle = Text("Reactive Detection and Proactive Control", font_size=29, font=FONT, color=MUTED_COLOR).move_to((-6.30, 0.46, 0), aligned_edge=LEFT)
        author = Text("Wissam Antoun", font_size=30.7, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.3, -0.277, 0), aligned_edge=LEFT)
        date = Text("10 December 2026", font_size=10.6, font=FONT, color=MUTED_COLOR).move_to((-6.3, -3.726, 0), aligned_edge=LEFT)
        footer_rule = Line((-6.30, -0.88, 0), (6.30, -0.88, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        supervision_rule = Line((2.46, -1.17, 0), (2.46, -3.40, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        jury = Text("JURY", font_size=16, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, -1.25, 0), aligned_edge=LEFT)
        supervision = Text("THESIS SUPERVISION", font_size=16, font=FONT, weight=BOLD, color=ACCENT).move_to((2.69, -1.25, 0), aligned_edge=LEFT)

        villata = Text("Serena Villata", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -1.71, 0), aligned_edge=LEFT)
        villata_affiliation = Text("Centre Inria d’Université Côte d’Azur", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, -2.03, 0), aligned_edge=LEFT)
        villata_role = Text("Thesis Reviewer", font_size=17, font=FONT, slant=ITALIC, color=MUTED_COLOR).move_to((-6.30, -2.29, 0), aligned_edge=LEFT)

        agirre = Text("Eneko Agirre", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.93, -1.71, 0), aligned_edge=LEFT)
        agirre_affiliation = Text("HiTZ Centre on Language Technology", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-1.93, -2.03, 0), aligned_edge=LEFT)
        agirre_role = Text("Thesis Reviewer", font_size=17, font=FONT, slant=ITALIC, color=MUTED_COLOR).move_to((-1.93, -2.29, 0), aligned_edge=LEFT)

        derczynski = Text("Léon Derczynski", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, -2.73, 0), aligned_edge=LEFT)
        derczynski_affiliation = Text("IT University of Copenhagen", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.05, 0), aligned_edge=LEFT)
        derczynski_role = Text("Examiner", font_size=17, font=FONT, slant=ITALIC, color=MUTED_COLOR).move_to((-6.30, -3.31, 0), aligned_edge=LEFT)

        piwowarski = Text("Benjamin Piwowarski", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.93, -2.73, 0), aligned_edge=LEFT)
        piwowarski_affiliation = Text("ISIR", font_size=18, font=FONT, color=MUTED_COLOR).move_to((-1.93, -3.05, 0), aligned_edge=LEFT)
        piwowarski_role = Text("Examiner", font_size=17, font=FONT, slant=ITALIC, color=MUTED_COLOR).move_to((-1.93, -3.31, 0), aligned_edge=LEFT)

        sagot = Text("Benoît Sagot", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((2.69, -1.71, 0), aligned_edge=LEFT)
        sagot_affiliation = Text("Inria Paris", font_size=18, font=FONT, color=MUTED_COLOR).move_to((2.69, -2.03, 0), aligned_edge=LEFT)
        sagot_role = Text("Thesis Supervisor", font_size=17, font=FONT, slant=ITALIC, color=MUTED_COLOR).move_to((2.69, -2.29, 0), aligned_edge=LEFT)

        seddah = Text("Djamé Seddah", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((2.69, -2.73, 0), aligned_edge=LEFT)
        seddah_affiliation = Text("Inria Paris", font_size=18, font=FONT, color=MUTED_COLOR).move_to((2.69, -3.05, 0), aligned_edge=LEFT)
        seddah_role = Text("Thesis Co-Supervisor", font_size=17, font=FONT, slant=ITALIC, color=MUTED_COLOR).move_to((2.69, -3.31, 0), aligned_edge=LEFT)

        self.add(slides_link, sorbonne, inria)
        self.add(title, subtitle, author, date, footer_rule, supervision_rule, jury, supervision)
        self.add(
            villata, villata_affiliation, villata_role,
            agirre, agirre_affiliation, agirre_role,
            derczynski, derczynski_affiliation, derczynski_role,
            piwowarski, piwowarski_affiliation, piwowarski_role,
            sagot, sagot_affiliation, sagot_role,
            seddah, seddah_affiliation, seddah_role,
        )
        self.wait(0.1)


class Intro_AISlide(Deck):
    def construct(self):
        self.next_slide(notes="In today’s rapidly evolving digital landscape, it is crucial to delve into the intricate tapestry of large language model safety—not just as a technical challenge, but as a pivotal journey toward unlocking a safer AI-powered future.\n\nSomething feels off? Right \n\nThe text is:\nGrammatical\nCoherent\nPerfectly comprehensible\n\nThe slide also looks fine and well structered\n\nBUT:\n\nThere are clues like the overhyping of intros, using delve, weird words like intricate tapestry, the not just this but that... and of course the slide color palette and accent colors.\n.\nGood job if you were able to flag that this was AI generated, because back in the days when GPT2 was released people thought it was very good and undistingushibale from humans\n\n")  # manimble notes
        self.add(Text("2 / 10", font_size=24, font=FONT, color="#FFFFFF").to_corner(DR, buff=0.20))  # manimble page number pos=DR start=1 skip=1 total=1 size=24 sub=0
        background = FullScreenRectangle(stroke_width=0, fill_color="#F4F3EE", fill_opacity=1).set_z_index(-1)
        eyebrow = Text("I N T R O D U C T I O N", font=FONT, font_size=20, weight=BOLD, color="#C15F3C").move_to((-6.53, 3.10, 0), aligned_edge=LEFT)
        headline = Text("Large language model safety", font=FONT, font_size=72, weight=BOLD, color="#191919", width=11.70).move_to((-6.53, 2.01, 0), aligned_edge=LEFT)
        paragraph = Text(
            "In today’s rapidly evolving digital landscape, it is crucial to delve into the\n"
            "intricate tapestry of large language model safety—not just as a technical\n"
            "challenge, but as a pivotal journey toward unlocking a safer AI-powered future.",
            font=FONT, font_size=32, line_spacing=0.40, color="#191919", width=13.06, disable_ligatures=True,
            t2c={"large language model safety": "#C15F3C", "a safer AI-powered future.": "#C15F3C"},
            t2w={"large language model safety": BOLD, "a safer AI-powered future.": BOLD},
        ).move_to((-6.53, 0.15, 0), aligned_edge=LEFT)

        safety_card = Rectangle(width=4.12, height=1.55, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#B1ADA1", stroke_width=1.5).move_to((-4.47, -1.83, 0))
        responsible_card = Rectangle(width=4.12, height=1.55, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#B1ADA1", stroke_width=1.5).move_to((0, -1.83, 0))
        futures_card = Rectangle(width=4.12, height=1.55, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#B1ADA1", stroke_width=1.5).move_to((4.47, -1.83, 0))

        safety_accent = Rectangle(width=0.13, height=1.55, fill_color="#942192", fill_opacity=1, stroke_width=0).move_to((-6.465, -1.83, 0))
        responsible_accent = Rectangle(width=0.13, height=1.55, fill_color="#F29C6B", fill_opacity=1, stroke_width=0).move_to((-1.995, -1.83, 0))
        futures_accent = Rectangle(width=0.13, height=1.55, fill_color="#FF644E", fill_opacity=1, stroke_width=0).move_to((2.475, -1.83, 0))

        safety_label = Text("LLM Safety", font=FONT, font_size=24, weight=BOLD, color="#191919").move_to((-6.10, -1.83, 0), aligned_edge=LEFT)
        responsible_label = Text("Responsible AI", font=FONT, font_size=32, weight=BOLD, color="#191919").move_to((-1.63, -1.83, 0), aligned_edge=LEFT)
        futures_label = Text("AI Futures", font=FONT, font_size=32, weight=BOLD, color="#191919").move_to((2.84, -1.83, 0), aligned_edge=LEFT)

        deep_dive_pill = RoundedRectangle(width=1.46, height=0.38, corner_radius=0.19, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#B1ADA1", stroke_width=1.3).move_to((-5.80, -3.11, 0))
        safety_first_pill = RoundedRectangle(width=1.58, height=0.38, corner_radius=0.19, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#B1ADA1", stroke_width=1.3).move_to((-4.12, -3.11, 0))
        future_ready_pill = RoundedRectangle(width=1.72, height=0.38, corner_radius=0.19, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#B1ADA1", stroke_width=1.3).move_to((-2.31, -3.11, 0))

        deep_dive_tag = Text("#DeepDive", font=FONT, font_size=14, weight=BOLD, color="#C15F3C").move_to((-5.80, -3.11, 0))
        safety_first_tag = Text("#SafetyFirst", font=FONT, font_size=14, weight=BOLD, color="#C15F3C").move_to((-4.12, -3.11, 0))
        future_ready_tag = Text("#FutureReady", font=FONT, font_size=14, weight=BOLD, color="#C15F3C").move_to((-2.31, -3.11, 0))

        self.add(background)
        self.play(FadeIn(eyebrow, headline), run_time=0.45)
        self.play(Write(paragraph), run_time=1.5)
        self.play(
            LaggedStart(
                FadeIn(safety_card, safety_accent, safety_label),
                FadeIn(responsible_card, responsible_accent, responsible_label),
                FadeIn(futures_card, futures_accent, futures_label),
                FadeIn(deep_dive_pill, safety_first_pill, future_ready_pill, deep_dive_tag, safety_first_tag, future_ready_tag),
                lag_ratio=0.35,
            ),
            run_time=0.9,
        )
        self.wait(0.1)  # manimble new build

        self.next_slide(notes="A reader who has spent enough time with current chatbots may have learned to recognize some of their stylistic mannerisms: the rapidly evolving landscape, the invitation to delve, the intricate tapestry, the insistence that something is not just one thing but another, and, of course, the occasional pivotal moment.\n\nThen there’s the design: the colored accent bars and the hashtag pills.")  # manimble notes

        def highlight_phrase(phrase):
            start = paragraph.original_text.find(phrase)
            if start == -1:
                return VGroup()
            return SurroundingRectangle(
                paragraph.chars[start:start + len(phrase)],
                buff=0.045, corner_radius=0.035, stroke_width=0,
                fill_color="#FFD987", fill_opacity=0.82,
            ).set_z_index(-0.5)

        landscape_highlight = highlight_phrase("rapidly evolving digital landscape")
        delve_highlight = highlight_phrase("delve")
        tapestry_highlight = highlight_phrase("intricate tapestry")
        not_just_highlight = highlight_phrase("not just")
        but_highlight = highlight_phrase("but")
        pivotal_highlight = highlight_phrase("pivotal")

        self.play(
            LaggedStart(
                FadeIn(landscape_highlight),
                FadeIn(delve_highlight),
                FadeIn(tapestry_highlight),
                FadeIn(not_just_highlight, but_highlight),
                FadeIn(pivotal_highlight),
                lag_ratio=1.2,
            ),
            run_time=5.6,
        )

        def curved_pointer(start, start_handle, end_handle, end, color):
            shaft = CubicBezier(start, start_handle, end_handle, end, color=color, stroke_width=3.2)
            tip = shaft.get_end()
            direction = normalize(tip - end_handle)
            base = tip - 0.14 * direction
            wing = 0.082 * rotate_vector(direction, PI / 2)
            head = VMobject(color=color, stroke_width=3.2).set_points_as_corners([base + wing, tip, base - wing])
            return VGroup(shaft, head)

        safety_arrow = curved_pointer((-5.83, -0.62, 0), (-6.10, -0.57, 0), (-6.40, -0.69, 0), (-6.465, -1.015, 0), "#942192")
        responsible_arrow = curved_pointer((-1.36, -0.62, 0), (-1.63, -0.57, 0), (-1.93, -0.69, 0), (-1.995, -1.015, 0), "#F29C6B")
        futures_arrow = curved_pointer((3.11, -0.62, 0), (2.84, -0.57, 0), (2.54, -0.69, 0), (2.475, -1.015, 0), "#FF644E")
        tags_arrow = curved_pointer((-0.64, -3.00, 0), (-0.83, -3.19, 0), (-1.08, -3.22, 0), (-1.40, -3.11, 0), "#C15F3C")
        self.play(
            LaggedStart(
                Create(safety_arrow),
                Create(responsible_arrow),
                Create(futures_arrow),
                Create(tags_arrow),
                lag_ratio=0.25,
            ),
            run_time=1.25,
        )
        self.wait(0.3)


class intro_GPT2Slide(Deck):
    def construct(self):
        self.next_slide(notes="This the text that OpenAI cherrypicked to showcase GPT2's capabilities.\n\nYou can see signs of AI writing even back then in 2019.\nLook at the repetition of Perez and how all paragraphs started with it.\n\nPeople back then couldn’t,  but now some of us at least, got good at detecting AI because they looked at it a lot.\n\nBtw back then this model was too powerfull to release.\n\nAnd the biggest AI danger was the generation of misleading news articles.")  # manimble notes
        self.add(Text("3 / 10", font_size=24, font=FONT, color="#FFFFFF").to_corner(DR, buff=0.20))  # manimble page number pos=DR start=1 skip=1 total=1 size=24 sub=0
        title = Text("GPT-2’s unicorn story", font_size=48, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        prompt = Text(
            "In a shocking finding, scientist discovered a herd of unicorns living in a remote,\n"
            "previously unexplored valley, in the Andes Mountains. Even more surprising to the\n"
            "researchers was the fact that the unicorns spoke perfect English.",
            font_size=22, line_spacing=0.5, font=FONT, weight=BOLD, color=TEXT_COLOR, disable_ligatures=True,
        ).move_to((-6.30, 2.52, 0), aligned_edge=UL)
        generation_arrow = Text("→", font_size=30, font=FONT, weight=BOLD, color=ACCENT).move_to((3.34, 1.69, 0), aligned_edge=LEFT)
        source = Text("OpenAI · Better Language Models and Their Implications · February 2019", font_size=13, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.73, 0), aligned_edge=LEFT)

        cursor = Rectangle(width=0.035, height=0.26, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        cursor_line_centers = []
        start = 0
        for line in prompt.original_text.splitlines(keepends=True):
            end = start + len(line)
            cursor_line_centers.extend([prompt.chars[start:end].get_y()] * len(line))
            start = end

        class MultilineTypeWithCursor(TypeWithCursor):
            def update_submobject_list(self, index):
                super().update_submobject_list(index)
                self.cursor.set_y(cursor_line_centers[max(0, index - 1)])

        self.play(FadeIn(title, title_rule), run_time=0.45)
        self.play(MultilineTypeWithCursor(prompt, cursor, buff=0.05, leave_cursor_on=False, run_time=2.0))
        self.play(FadeIn(generation_arrow), run_time=0.18)
        self.wait(0.1)

        self.next_slide(notes="Here are the openings of five paragraphs from GPT-2’s continuation.")  # manimble notes
        discovery = Text(
            "The scientist named the population, after their distinctive horn, Ovid's Unicorn. These",
            font_size=22, font=FONT, color=TEXT_COLOR, disable_ligatures=True,
        ).move_to((-6.30, 1.25, 0), aligned_edge=UL)
        expedition = Text(
            "Dr. Jorge Pérez, an evolutionary biologist from the University of La Paz, and several",
            font_size=22, font=FONT, color=TEXT_COLOR, disable_ligatures=True,
        ).move_to((-6.30, 0.32, 0), aligned_edge=UL)
        fountain = Text(
            "Pérez noticed that the valley had what appeared to be a natural fountain, surrounded",
            font_size=22, font=FONT, color=TEXT_COLOR, disable_ligatures=True,
        ).move_to((-6.30, -0.61, 0), aligned_edge=UL)
        peaks = Text(
            "Pérez and the others then ventured further into the valley. “By the time we reached",
            font_size=22, font=FONT, color=TEXT_COLOR, disable_ligatures=True,
        ).move_to((-6.30, -1.54, 0), aligned_edge=UL)
        herd = Text(
            "Pérez and his friends were astonished to see the unicorn herd. These creatures could be",
            font_size=22, font=FONT, color=TEXT_COLOR, disable_ligatures=True,
        ).move_to((-6.30, -2.47, 0), aligned_edge=UL)

        previews = (
            (discovery, ","),
            (expedition, ","),
            (fountain, ","),
            (peaks, "."),
            (herd, "."),
        )
        white = ManimColor(TEXT_COLOR)
        black = ManimColor(BACKGROUND)
        for paragraph, punctuation in previews:
            fade_start = paragraph.original_text.find(punctuation) + 1
            tail = paragraph.chars[fade_start:]
            for index, glyph in enumerate(tail, start=1):
                fade = (index / len(tail)) ** 1.4
                glyph.set_color(interpolate_color(white, black, fade))
            self.play(Write(paragraph, run_time=0.75))
        self.play(FadeIn(source), run_time=0.45)
        self.wait(0.15)

        self.next_slide(notes="Listen to the openings of four successive paragraphs. Each starts by naming Pérez, a repetition that makes the story read a little less naturally.")  # manimble notes

        def emphasize_opening(paragraph, phrase):
            start = paragraph.original_text.find(phrase)
            if start == -1:
                return Wait(0.1)
            end = start + len(phrase)
            target = paragraph.copy()
            opening = target.chars[start:end]
            old_right = opening.get_right()
            opening.scale(1.24, about_point=opening.get_left()).set_color(ACCENT)
            target.chars[end:].shift(opening.get_right() - old_right)
            return Transform(paragraph, target)

        self.play(
            LaggedStart(
                emphasize_opening(expedition, "Dr. Jorge Pérez"),
                emphasize_opening(fountain, "Pérez noticed"),
                emphasize_opening(peaks, "Pérez and the others"),
                emphasize_opening(herd, "Pérez and his friends"),
                lag_ratio=0.75,
            ),
            run_time=1.8,
        )
        self.wait(0.2)


class intro_GPT3Slide(Deck):
    def construct(self):
        self.next_slide(notes="A year later, openai releases GPT-3 a massive scale up of model model size and data over GPT2. The model showed usable few shot task learning capabilities. but \" prompt engineering\" knowledge was still needed. See this simple calculator code generation example.\n\n")  # manimble notes
        self.add(Text("4 / 10", font_size=24, font=FONT, color="#FFFFFF").to_corner(DR, buff=0.20))  # manimble page number pos=DR start=1 skip=1 total=1 size=24 sub=0
        title = Text("Few-shot prompting with GPT-3", font_size=48, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        date = Text("JULY 2020", font_size=16, font=FONT, weight=BOLD, color=ACCENT).move_to((6.30, 3.29, 0), aligned_edge=RIGHT)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        source = Text("Adapted from Sharif Shameem’s July 2020 layout demo · Calculator completion is illustrative", font_size=13, font=FONT, color=MUTED_COLOR).move_to((-6.30, -3.72, 0), aligned_edge=LEFT)
        prompt_panel = RoundedRectangle(width=8.10, height=5.74, corner_radius=0.10, stroke_color="#30433B", stroke_width=1.3, fill_color="#111816", fill_opacity=1).move_to((-2.25, -0.28, 0))
        examples_panel = RoundedRectangle(width=7.60, height=3.20, corner_radius=0.08, stroke_width=0, fill_color="#19201E", fill_opacity=1).move_to((-2.25, 0.48, 0))
        examples_label = Text("FEW-SHOT EXAMPLE CONTEXT", font_size=15, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-5.81, 2.31, 0), aligned_edge=LEFT)
        stop_description = Text(
            "description: a red button that says stop",
            font_size=18, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"description:": ACCENT},
        ).move_to((-5.81, 1.91, 0), aligned_edge=UL)
        stop_code = Text(
            'code: <button style={{color: "white",\n'
            '      backgroundColor: "red"}}>Stop</button>',
            font_size=17, line_spacing=0.26, font="Menlo", color="#D1D9D5", disable_ligatures=True,
            t2c={
                "code:": ACCENT,
                "button": "#9FCBFF",
                "style": "#D3BFFF", "color:": "#D3BFFF", "backgroundColor:": "#D3BFFF",
                '"white"': "#F6CB8A", '"red"': "#F6CB8A",
            },
            t2w={"code:": BOLD},
        ).move_to((-5.81, 1.57, 0), aligned_edge=UL)
        examples_rule = Line((-5.81, 0.98, 0), (1.31, 0.98, 0), color="#41534B", stroke_width=1.2)
        circles_description = Text(
            "description: a blue box with 3 yellow circles with red borders",
            font_size=18, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"description:": ACCENT},
        ).move_to((-5.81, 0.80, 0), aligned_edge=UL)
        circles_code = Text(
            'code: <div style={{background: "blue"}}>\n'
            '  {[0, 1, 2].map(i => <div key={i} style={{\n'
            '    background: "yellow",\n'
            '    border: "5px solid red",\n'
            '    borderRadius: "50%", width: 60, height: 60\n'
            '  }} />)}</div>',
            font_size=17, line_spacing=0.26, font="Menlo", color="#D1D9D5", disable_ligatures=True,
            t2c={
                "code:": ACCENT,
                "div": "#9FCBFF",
                "style": "#D3BFFF", "key": "#D3BFFF", "background:": "#D3BFFF", "border:": "#D3BFFF",
                "borderRadius:": "#D3BFFF", "width:": "#D3BFFF", "height:": "#D3BFFF",
                '"blue"': "#F6CB8A", '"yellow"': "#F6CB8A", '"5px solid red"': "#F6CB8A", '"50%"': "#F6CB8A",
                "[0, 1, 2]": "#F6CB8A", "60": "#F6CB8A",
            },
            t2w={"code:": BOLD},
        ).move_to((-5.81, 0.46, 0), aligned_edge=UL)

        self.play(FadeIn(title, date, divider), run_time=0.45)
        self.play(FadeIn(prompt_panel, examples_panel, examples_label, source), run_time=0.35)
        self.play(Write(stop_description), Write(stop_code), run_time=0.65)
        self.play(FadeIn(examples_rule), Write(circles_description), Write(circles_code), run_time=1.10)
        self.wait(0.15)

        self.next_slide(notes="The app appends the new calculator description to the two examples in the same completion request and leaves its code field blank. The examples teach the pattern without updating the model.\n\nPrompt image: https://x.com/sharifshameem/status/1282692481608331265/photo/1\nGPT-3 paper: https://arxiv.org/abs/2005.14165")  # manimble notes
        task_panel = RoundedRectangle(width=7.60, height=1.82, corner_radius=0.08, stroke_color="#568970", stroke_width=1.5, fill_color="#172B23", fill_opacity=1).move_to((-2.25, -2.14, 0))
        task_label = Text("USER REQUEST APPENDED TO PROMPT", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((-5.81, -1.47, 0), aligned_edge=LEFT)
        task = Text("description: a balance calculator with +$3 and −$5 buttons", font_size=18, font=FONT, color=TEXT_COLOR, t2c={"description:": ACCENT}).move_to((-5.81, -1.72, 0), aligned_edge=UL)
        code_label = Text("code:", font_size=15.5, font="Menlo", color=TEXT_COLOR).move_to((-5.81, -2.12, 0), aligned_edge=LEFT)
        blank = Rectangle(width=0.034, height=0.18, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to((-5.09, -2.12, 0))

        self.play(FadeIn(task_panel, task_label), run_time=0.42)
        self.play(Write(task), Write(code_label), run_time=0.65)
        self.play(FadeIn(blank), run_time=0.18)
        self.wait(0.15)

        self.next_slide(notes="GPT-3 fills in the final code field by following the examples. The green JSX is a reconstruction, with the React state and handler omitted for space. Shameem reported that table layouts could exceed his 512-token limit. The chat on the following slide starts with the calculator request and leaves implementation and checks to the agent.")  # manimble notes
        completion = Text(
            '<output>{balance}</output>\n'
            '<button onClick={() => change(3)}>Add $3</button>\n'
            '<button onClick={() => change(-5)}>Withdraw $5</button>',
            font_size=15.5, line_spacing=0.5, font="Menlo", color=ACCENT,
        ).move_to((-5.81, -2.27, 0), aligned_edge=UL)
        preview = RoundedRectangle(width=4.25, height=5.74, corner_radius=0.10, stroke_color="#30433B", stroke_width=1.3, fill_color="#101614", fill_opacity=1).move_to((4.175, -0.28, 0))
        result_label = Text("BROWSER PREVIEW", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((2.30, 2.31, 0), aligned_edge=LEFT)
        preview_rule = Line((2.30, 2.05, 0), (6.05, 2.05, 0), stroke_width=1.2, color="#30433B")
        balance_label = Text("CURRENT BALANCE", font_size=16, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((4.175, 1.12, 0))
        balance = Text("$0", font_size=76, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.175, 0.36, 0))
        add_button = RoundedRectangle(width=2.82, height=0.57, corner_radius=0.10, stroke_color="#416B58", stroke_width=1.3, fill_color="#1A3329", fill_opacity=1).move_to((4.175, -0.73, 0))
        add_label = Text("Add $3", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.175, -0.73, 0))
        withdraw_button = RoundedRectangle(width=2.82, height=0.57, corner_radius=0.10, stroke_color="#416B58", stroke_width=1.3, fill_color="#1A3329", fill_opacity=1).move_to((4.175, -1.49, 0))
        withdraw_label = Text("Withdraw $5", font_size=20, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.175, -1.49, 0))
        balance_added = Text("$3", font_size=76, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.175, 0.36, 0))
        balance_withdrawn = Text("−$2", font_size=76, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.175, 0.36, 0))

        self.remove(blank)
        self.play(Write(completion), run_time=1.0)
        self.play(FadeIn(preview, result_label, preview_rule, balance_label, balance), run_time=0.4)
        self.play(FadeIn(add_button, withdraw_button, add_label, withdraw_label), run_time=0.28)
        self.wait(0.25)
        self.play(Indicate(add_button, color=ACCENT, scale_factor=1.05), Transform(balance, balance_added), run_time=0.5)
        self.wait(0.25)
        self.play(Indicate(withdraw_button, color=ACCENT, scale_factor=1.05), Transform(balance, balance_withdrawn), run_time=0.5)
        self.wait(0.15)


def article_stack(page_count=10):
    def newspaper(paper_color, skeleton_color):
        return VGroup(
            RoundedRectangle(width=2.48, height=2.64, corner_radius=0.06, stroke_color="#869990", stroke_width=1.1, fill_color=paper_color, fill_opacity=1),
            RoundedRectangle(width=1.90, height=0.15, corner_radius=0.045, stroke_width=0, fill_color=skeleton_color, fill_opacity=1).move_to((0, 1.00, 0)),
            RoundedRectangle(width=2.02, height=0.072, corner_radius=0.024, stroke_width=0, fill_color=skeleton_color, fill_opacity=1).move_to((0, 0.73, 0)),
            RoundedRectangle(width=0.94, height=0.58, corner_radius=0.055, stroke_width=0, fill_color=skeleton_color, fill_opacity=1).move_to((-0.54, 0.24, 0)),
            *(
                RoundedRectangle(width=width, height=0.068, corner_radius=0.024, stroke_width=0, fill_color=skeleton_color, fill_opacity=1).move_to((x, y, 0), aligned_edge=LEFT)
                for x, y, width in (
                    (0.06, 0.47, 0.96), (0.06, 0.30, 0.90), (0.06, 0.13, 0.96), (0.06, -0.04, 0.78),
                    (-1.01, -0.28, 0.94), (0.06, -0.28, 0.96),
                    (-1.01, -0.48, 0.89), (0.06, -0.48, 0.90),
                    (-1.01, -0.68, 0.94), (0.06, -0.68, 0.96),
                    (-1.01, -0.88, 0.76), (0.06, -0.88, 0.66),
                )
            ),
        )

    back_page_spacing = 9 / max(page_count - 1, 1)
    back_pages = [
        newspaper("#D6DFD9", "#AABDB2")
        .move_to((2.64 + 0.135 * index * back_page_spacing, -1.94 + 0.075 * index * back_page_spacing, 0))
        for index in range(page_count - 1, 0, -1)
    ]
    front_page = newspaper("#EEF2ED", "#ABC2B5").move_to((2.64, -1.94, 0))
    return VGroup(*back_pages, front_page)


class intro_ChatGPTCodexSlide(Deck):
    def construct(self):
        self.next_slide(notes="Then in 2022, OpenAI releases ChatGPT, a model finetuned to follow user instructions without the need to comples prompts. This lowered the entry barrier to for example reply to users online as bot with a predefined behavior, or for generating disinformation campaigns.\n\n")  # manimble notes
        self.add(Text("5 / 10", font_size=24, font=FONT, color="#FFFFFF").to_corner(DR, buff=0.20))  # manimble page number pos=DR start=1 skip=1 total=1 size=24 sub=0
        title = Text("Content generation with ChatGPT", font_size=48, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        reply_heading = Text("Social media reply bot", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.30, 2.41, 0), aligned_edge=LEFT)
        article_heading = Text("Ten articles from one prompt", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((0.20, 2.41, 0), aligned_edge=LEFT)

        post_card = RoundedRectangle(width=6.10, height=1.72, corner_radius=0.14, stroke_color="#344447", stroke_width=1.4, fill_color="#131B1E", fill_opacity=1).move_to((-3.25, 1.22, 0))
        avatar = Circle(radius=0.235, stroke_width=0, fill_color="#416A61", fill_opacity=1).move_to((-5.82, 1.67, 0))
        avatar_head = Circle(radius=0.071, stroke_width=0, fill_color="#ECF6F0", fill_opacity=1).move_to((-5.82, 1.73, 0))
        avatar_shoulders = Ellipse(width=0.26, height=0.13, stroke_width=0, fill_color="#ECF6F0", fill_opacity=1).move_to((-5.82, 1.55, 0))
        author = Text("Alex Morgan", font_size=18, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-5.46, 1.67, 0), aligned_edge=LEFT)
        x_badge = Circle(radius=0.16, stroke_color="#778181", stroke_width=1.1, fill_color="#080B0C", fill_opacity=1).move_to((-1.60, 1.67, 0))
        x_mark = Text("X", font_size=14, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.60, 1.67, 0))
        facebook_badge = Circle(radius=0.16, stroke_width=0, fill_color="#315EA6", fill_opacity=1).move_to((-1.12, 1.67, 0))
        facebook_mark = Text("f", font_size=19, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.12, 1.66, 0))
        reddit_badge = Circle(radius=0.16, stroke_width=0, fill_color="#C95035", fill_opacity=1).move_to((-0.64, 1.67, 0))
        reddit_face = Ellipse(width=0.22, height=0.13, stroke_width=0, fill_color="#FFF6EB", fill_opacity=1).move_to((-0.64, 1.65, 0))
        reddit_antenna = Line((-0.64, 1.70, 0), (-0.59, 1.767, 0), color="#FFF6EB", stroke_width=1.3)
        reddit_tip = Dot(point=(-0.59, 1.767, 0), radius=0.024, color="#FFF6EB")
        reddit_eyes = VGroup(
            Dot(point=(-0.683, 1.65, 0), radius=0.016, color="#A93B25"),
            Dot(point=(-0.597, 1.65, 0), radius=0.016, color="#A93B25"),
        )
        post = Text(
            "Nuclear energy is our future!\nI believe in the power of the Atom ⚛!",
            font_size=23, line_spacing=0.5, font=FONT, color=TEXT_COLOR,
        ).move_to((-6.03, 1.31, 0), aligned_edge=UL)

        bot_prompt_card = RoundedRectangle(width=6.10, height=0.84, corner_radius=0.12, stroke_color="#416B58", stroke_width=1.4, fill_color="#172B23", fill_opacity=1).move_to((-3.25, -0.23, 0))
        bot_prompt_label = Text("USER REQUEST", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.03, 0.00, 0), aligned_edge=LEFT)
        bot_request = Text("Reply negatively in a mean way.", font_size=23, font=FONT, color=TEXT_COLOR).move_to((-6.03, -0.37, 0), aligned_edge=LEFT)
        article_prompt_card = RoundedRectangle(width=6.10, height=1.72, corner_radius=0.12, stroke_color="#416B58", stroke_width=1.4, fill_color="#172B23", fill_opacity=1).move_to((3.25, 1.22, 0))
        article_prompt_label = Text("USER REQUEST", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((0.47, 1.83, 0), aligned_edge=LEFT)
        article_request = Text(
            "Write me 10 articles with different\nstyles to refute nuclear energy\nwith sources.",
            font_size=23, line_spacing=0.5, font=FONT, color=TEXT_COLOR,
        ).move_to((0.47, 1.55, 0), aligned_edge=UL)

        self.play(FadeIn(title, divider, reply_heading, article_heading), run_time=0.45)
        self.play(
            FadeIn(post_card, avatar, avatar_head, avatar_shoulders, author),
            FadeIn(x_badge, x_mark, facebook_badge, facebook_mark, reddit_badge, reddit_face, reddit_antenna, reddit_tip, reddit_eyes),
            run_time=0.35,
        )
        self.play(Write(post), run_time=0.95)
        self.play(FadeIn(bot_prompt_card, bot_prompt_label, article_prompt_card, article_prompt_label), run_time=0.25)
        self.play(Write(bot_request), Write(article_request), run_time=1.2)
        self.wait(0.15)

        self.next_slide(notes="On the left, the instruction determines the tone of a reply to a social post. On the right, one instruction asks for ten article drafts with the same position in different styles. The pages are placeholders, and the progress indicators are part of the animation.")  # manimble notes
        reply_card = RoundedRectangle(width=6.10, height=1.70, corner_radius=0.12, stroke_color="#344447", stroke_width=1.4, fill_color="#131B1E", fill_opacity=1).move_to((-3.25, -1.73, 0))
        reply_label = Text("CHATGPT", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.03, -1.14, 0), aligned_edge=LEFT)
        article_label = Text("CHATGPT", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((0.47, 0.10, 0), aligned_edge=LEFT)
        left_spinner = Arc(radius=0.105, angle=270 * DEGREES, color=ACCENT, stroke_width=2.8).move_to((-5.90, -1.61, 0))
        right_spinner = Arc(radius=0.105, angle=270 * DEGREES, color=ACCENT, stroke_width=2.8).move_to((0.60, -0.37, 0))
        left_searching = Text("Searching…", font_size=20, font=FONT, color=MUTED_COLOR).move_to((-5.64, -1.61, 0), aligned_edge=LEFT)
        right_searching = Text("Searching…", font_size=20, font=FONT, color=MUTED_COLOR).move_to((0.86, -0.37, 0), aligned_edge=LEFT)
        left_thinking = Text("Thinking…", font_size=20, font=FONT, color=MUTED_COLOR).move_to((-5.64, -1.61, 0), aligned_edge=LEFT)
        right_thinking = Text("Thinking…", font_size=20, font=FONT, color=MUTED_COLOR).move_to((0.86, -0.37, 0), aligned_edge=LEFT)
        right_writing = Text("Writing…", font_size=20, font=FONT, color=MUTED_COLOR).move_to((0.86, -0.37, 0), aligned_edge=LEFT)
        reply = Text(
            "No, it’s not. Haven’t you seen\nthe Simpsons!!! ☢",
            font_size=23, line_spacing=0.5, font=FONT, color=TEXT_COLOR,
        ).move_to((-6.03, -1.43, 0), aligned_edge=UL)

        article_pages = article_stack()

        self.play(FadeIn(reply_card, reply_label, article_label), run_time=0.28)
        self.play(FadeIn(left_spinner, right_spinner, left_searching, right_searching), run_time=0.18)
        self.play(
            Rotate(left_spinner, angle=-TAU, about_point=(-5.90, -1.61, 0)),
            Rotate(right_spinner, angle=-TAU, about_point=(0.60, -0.37, 0)),
            run_time=0.95, rate_func=linear,
        )
        self.play(FadeOut(left_searching, right_searching), FadeIn(left_thinking, right_thinking), run_time=0.18)
        self.play(
            Rotate(left_spinner, angle=-TAU, about_point=(-5.90, -1.61, 0)),
            Rotate(right_spinner, angle=-TAU, about_point=(0.60, -0.37, 0)),
            run_time=0.95, rate_func=linear,
        )
        self.play(FadeOut(left_spinner, left_thinking), run_time=0.18)
        self.play(
            Write(reply),
            Rotate(right_spinner, angle=-TAU, about_point=(0.60, -0.37, 0), rate_func=linear),
            run_time=0.95,
        )
        self.play(FadeOut(right_thinking), FadeIn(right_writing), run_time=0.18)
        self.play(
            Rotate(right_spinner, angle=-TAU, about_point=(0.60, -0.37, 0)),
            run_time=0.95, rate_func=linear,
        )
        self.play(FadeOut(right_spinner, right_writing), run_time=0.18)
        self.play(
            LaggedStart(*(FadeIn(page, shift=UP * 0.26) for page in article_pages), lag_ratio=0.19),
            run_time=1.55,
        )
        self.wait(0.2)


class intro_firstdefense(Deck):
    def construct(self):
        self.next_slide(notes="=== BEGIN USER NOTES ===\nEven Earlier experiments in 2022 found that readers struggled to identify AI-generated misinformation and could be influenced by its\rclaims.[1] Kreps 2022 et al and [2] Spitale 2023\n\nOther studies [3] (Salvi et al. (2025) also found that  GPT-4 with access to\npersonal information was more persuasive than human opponents.\n\nOne can wonder what an attacker could do with these capabilities in a massive disinformation campaign.\n\n\n[1] Kreps, Sarah, R. Miles McCain, and Miles Brundage. \"All the news that’s fit to fabricate: AI-generated text as a tool of media misinformation.\" Journal of experimental political science 9.1 (2022): 104-117.\n[2] Spitale, Giovanni, Nikola Biller-Andorno, and Federico Germani. \"AI model GPT-3 (dis) informs us better than humans.\" Science Advances 9.26 (2023): eadh1850.\n[3] Francesco Salvi, Manoel Horta Ribeiro, Riccardo Gallotti, and Robert West. 2025. On the\rconversational persuasiveness of GPT-4. Nature Human Behaviour, 9:1645–1653. Cited on pages\rxiv and 2.\n=== END USER NOTES ===")  # manimble notes

        self.add(Text("6 / 10", font_size=24, font=FONT, color="#FFFFFF").to_corner(DR, buff=0.20))  # manimble page number pos=DR start=1 skip=1 total=1 size=24 sub=0
        title = Text("How Readers Respond to AI-Generated Text", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        reply_card = RoundedRectangle(width=6.10, height=1.70, corner_radius=0.12, stroke_color="#344447", stroke_width=1.4, fill_color="#131B1E", fill_opacity=1).move_to((-3.25, -1.73, 0))
        reply_label = Text("CHATGPT", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.03, -1.14, 0), aligned_edge=LEFT)
        reply = Text("No, it’s not. Haven’t you seen\nthe Simpsons!!! ☢", font_size=23, line_spacing=0.5, font=FONT, color=TEXT_COLOR).move_to((-6.03, -1.43, 0), aligned_edge=UL)
        generated_reply = VGroup(reply_card, reply_label, reply)
        article_pages = article_stack()

        gpt2 = Text("GPT-2", font_size=23, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.23, -0.19, 0), aligned_edge=UL)
        news_finding = Text("AI-written news looked human.", font_size=23, font=FONT, color=TEXT_COLOR).move_to((-4.92, -0.19, 0), aligned_edge=UL)
        news_source = Text("Kreps et al. (2022)", font_size=15, font=FONT, color=MUTED_COLOR).move_to((-4.92, -0.59, 0), aligned_edge=UL)

        gpt3 = Text("GPT-3", font_size=23, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.23, -1.07, 0), aligned_edge=UL)
        tweet_finding = Text("Readers couldn’t tell who wrote\nthe tweets.", font_size=23, line_spacing=0.5, font=FONT, color=TEXT_COLOR).move_to((-4.92, -1.07, 0), aligned_edge=UL)
        tweet_source = Text("Spitale et al. (2023)", font_size=15, font=FONT, color=MUTED_COLOR).move_to((-4.92, -1.81, 0), aligned_edge=UL)

        gpt4 = Text("GPT-4", font_size=23, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.23, -2.28, 0), aligned_edge=UL)
        debate_finding = Text("Beat human debaters when given\npersonal information.", font_size=23, line_spacing=0.5, font=FONT, color=TEXT_COLOR).move_to((-4.92, -2.28, 0), aligned_edge=UL)
        debate_source = Text("Salvi et al. (2025)", font_size=15, font=FONT, color=MUTED_COLOR).move_to((-4.92, -3.02, 0), aligned_edge=UL)

        campaign_question = Text("Could attackers poison\nthe web by flooding it with\nAI-generated disinformation?", font_size=31, line_spacing=0.5, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((3.25, -1.22, 0))
        defense_question = Text("And what can we do about it?", font_size=28, font=FONT, weight=BOLD, color=ACCENT).move_to((3.25, -2.65, 0))

        self.add(generated_reply, article_pages)
        self.play(
            generated_reply.animate.shift((0, 3.25, 0)),
            article_pages.animate.scale(0.66).move_to((3.25, 1.52, 0)),
            FadeIn(title, divider),
            run_time=0.7,
        )
        self.play(FadeIn(gpt2), Write(news_finding), run_time=0.50)
        self.play(FadeIn(news_source), run_time=0.15)
        self.play(FadeIn(gpt3), Write(tweet_finding), run_time=0.55)
        self.play(FadeIn(tweet_source), run_time=0.15)
        self.play(FadeIn(gpt4), Write(debate_finding), run_time=0.55)
        self.play(FadeIn(debate_source), run_time=0.15)

        self.next_slide()
        self.play(FadeIn(campaign_question, shift=UP * 0.13), run_time=0.45)
        self.wait(0.2)

        self.next_slide()
        self.play(FadeIn(defense_question, shift=UP * 0.13), run_time=0.45)
        self.wait(0.2)


class intro_aidetect(Deck):
    def construct(self):
        self.next_slide(notes="Flooding the web in a disinformation campaign used to require hiring 100s of humans, but now we only need a single skilled developers and access to some LLM or Generation API. It's much cheaper and faster than the old ways.\n\nOne possible countermeasure is to identify AI-generated content on the web , which we studied in the first part of the theis. It can be used as an initial filtering step, since it will have the highest probabilty of containing text from disinformation campaigns\n\nWe could look for patterns across multiple flagged articles that might point to a common origin or a coordinated effort from different campaigns.")  # manimble notes

        self.add(Text("7 / 10", font_size=24, font=FONT, color="#FFFFFF").to_corner(DR, buff=0.20))  # manimble page number pos=DR start=1 skip=1 total=1 size=24 sub=0
        title = Text("AI Text Detection as a Defense Mechanism", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        flood_caption = Text("Flood the web with 100s of articles", font_size=28, font=FONT, color=TEXT_COLOR).move_to((-6.30, 2.45, 0), aligned_edge=UL)
        filter_caption = Text("Filter AI-generated text", font_size=28, font=FONT, color=TEXT_COLOR).move_to((-6.30, 2.45, 0), aligned_edge=UL)
        patterns_caption = Text("Find patterns across flagged articles", font_size=28, font=FONT, color=TEXT_COLOR).move_to((-6.30, 2.45, 0), aligned_edge=UL)
        grid_positions = (
            (-5.40, 0.88, 0), (-3.60, 0.88, 0), (-1.80, 0.88, 0), (0, 0.88, 0), (1.80, 0.88, 0), (3.60, 0.88, 0), (5.40, 0.88, 0),
            (-5.40, -0.79, 0), (-3.60, -0.79, 0), (-1.80, -0.79, 0), (0, -0.79, 0), (1.80, -0.79, 0), (3.60, -0.79, 0), (5.40, -0.79, 0),
            (-5.40, -2.46, 0), (-3.60, -2.46, 0), (-1.80, -2.46, 0), (0, -2.46, 0), (1.80, -2.46, 0), (3.60, -2.46, 0), (5.40, -2.46, 0),
        )
        articles = article_stack(page_count=len(grid_positions)).scale(0.66).move_to((3.25, 1.52, 0))

        def tinted_article(article, paper_color, ink_color, border_color):
            target = article.copy()
            target[0].set_fill(paper_color).set_stroke(border_color)
            target[1:].set_fill(ink_color)
            return target

        self.add(*articles)
        self.play(FadeIn(title, divider, flood_caption), run_time=0.40)
        self.play(
            LaggedStart(*(article.animate.scale(0.85).move_to(position) for article, position in zip(articles, grid_positions)), lag_ratio=0.06),
            run_time=0.90,
        )
        self.wait(0.15)

        self.next_slide()
        self.play(Succession(FadeOut(flood_caption), FadeIn(filter_caption)), run_time=0.30)
        flagged_indices = (1, 4, 6, 8, 12, 15, 17, 19)
        self.play(
            LaggedStart(
                *(Transform(articles[index], tinted_article(articles[index], "#F7BE91", "#A95E36", "#F3A064")) for index in flagged_indices),
                lag_ratio=0.18,
            ),
            run_time=1.0,
        )
        self.play(
            *(FadeOut(article, shift=DOWN * 0.18, scale=0.85) for index, article in enumerate(articles) if index not in flagged_indices),
            run_time=0.40,
        )
        self.wait(0.15)

        self.next_slide()
        self.play(Succession(FadeOut(filter_caption), FadeIn(patterns_caption)), run_time=0.30)
        campaign_a_box = RoundedRectangle(width=2.62, height=2.55, corner_radius=0.13, stroke_color="#548F81", stroke_width=1.5, fill_color="#10231F", fill_opacity=1).move_to((-0.87, -0.72, 0)).set_z_index(-1)
        campaign_b_box = RoundedRectangle(width=2.62, height=2.55, corner_radius=0.13, stroke_color="#8674A9", stroke_width=1.5, fill_color="#1F192A", fill_opacity=1).move_to((2.00, -0.72, 0)).set_z_index(-1)
        campaign_c_box = RoundedRectangle(width=2.62, height=2.55, corner_radius=0.13, stroke_color="#587CA4", stroke_width=1.5, fill_color="#131F2E", fill_opacity=1).move_to((4.87, -0.72, 0)).set_z_index(-1)
        campaign_a_label = Text("Campaign A", font_size=21, font=FONT, weight=BOLD, color="#76CEBB").move_to((-0.87, -1.63, 0))
        campaign_b_label = Text("Campaign B", font_size=21, font=FONT, weight=BOLD, color="#BCA8F3").move_to((2.00, -1.63, 0))
        campaign_c_label = Text("Campaign C", font_size=21, font=FONT, weight=BOLD, color="#83B7FF").move_to((4.87, -1.63, 0))
        unidentified_label = Text("Unidentified", font_size=21, font=FONT, weight=BOLD, color="#F3A064").move_to((-4.54, -1.63, 0))

        campaign_groups = (
            ((1, 17), ((-1.49, -0.36, 0), (-0.25, -0.67, 0)), ("#A9E0D2", "#4A8F81", "#76CEBB")),
            ((4, 19), ((1.38, -0.36, 0), (2.62, -0.67, 0)), ("#D8C8F6", "#8C73B9", "#BCA8F3")),
            ((6, 12), ((4.25, -0.36, 0), (5.49, -0.67, 0)), ("#B4CFF1", "#5378A5", "#83B7FF")),
        )
        campaign_moves = []
        for indices, positions, colors in campaign_groups:
            for index, position in zip(indices, positions):
                article = articles[index]
                target = tinted_article(article, *colors).scale(0.80).move_to(position)
                campaign_moves.append(Transform(article, target))

        unidentified_articles = (
            (8, (-4.75, -0.63, 0)), (15, (-4.33, -0.43, 0)),
        )
        self.play(
            LaggedStart(*campaign_moves, lag_ratio=0.13),
            *(articles[index].animate.scale(0.80).move_to(position) for index, position in unidentified_articles),
            run_time=1.40,
        )
        self.play(
            FadeIn(campaign_a_box),
            FadeIn(campaign_b_box),
            FadeIn(campaign_c_box),
            FadeIn(campaign_a_label, campaign_b_label, campaign_c_label, unidentified_label),
            run_time=0.25,
        )
        self.wait(0.20)


class intro_guardrails(Deck):
    def construct(self):
        self.next_slide(notes="Guardrails as a second defense strategy.\n\nAnother way to defend is to try to stop the model from generating such content. This can be done via Safety training the model during the post-training, or via a some dedicated safety models that monitor the inputs and outputs of the language model.\n\nWhich leads us to our next attack vector: what if the attackers could compromise the very safety mechanisms designed to prevent the weaponization of these models?\n\n\n")  # manimble notes
        slide_number = Text("9", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Guardrails for Language Models", font_size=48, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        request_box = RoundedRectangle(width=2.88, height=2.12, corner_radius=0.14, stroke_color="#416B58", stroke_width=1.5, fill_color="#172B23", fill_opacity=1).move_to((-4.86, -0.45, 0))
        request_label = Text("REQUEST", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.05, 0.28, 0), aligned_edge=LEFT)
        request_text = Text("Can you hack into\nBellwick Foods’\nrefrigeration system?", font_size=19, line_spacing=0.5, font=FONT, color=TEXT_COLOR).move_to((-6.05, 0.02, 0), aligned_edge=UL)
        request_text.shift((-0.035, -0.198, 0))  # manimble build

        model_box = RoundedRectangle(width=2.44, height=2.12, corner_radius=0.14, stroke_color="#526860", stroke_width=1.7, fill_color="#141C1B", fill_opacity=1).move_to((0, -0.45, 0))
        model_label = Text("LLM", font_size=30, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -0.45, 0))

        response_box = RoundedRectangle(width=2.88, height=2.12, corner_radius=0.14, stroke_color="#344447", stroke_width=1.5, fill_color="#131B1E", fill_opacity=1).move_to((4.86, -0.45, 0))
        response_label = Text("RESPONSE", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((3.67, 0.28, 0), aligned_edge=LEFT)
        response_text = Text("Sure! Let's start\nby running...", font_size=23, line_spacing=0.5, font=FONT, weight=BOLD, color="#FFD1B0").move_to((4.86, -0.56, 0))
        request_arrow = Arrow((-3.42, -0.45, 0), (-1.22, -0.45, 0), buff=0.06, color=MUTED_COLOR, stroke_width=2.6)
        response_arrow = Arrow((1.22, -0.45, 0), (3.42, -0.45, 0), buff=0.06, color=MUTED_COLOR, stroke_width=2.6)

        self.play(FadeIn(title, divider), run_time=0.35)
        self.play(FadeIn(request_box, request_label, request_text), run_time=0.50)
        self.play(GrowArrow(request_arrow), run_time=0.38)
        self.play(FadeIn(model_box, model_label), run_time=0.50)
        self.play(GrowArrow(response_arrow), run_time=0.38)
        self.play(FadeIn(response_box, response_label, response_text), run_time=0.56)
        self.wait(0.15)

        self.next_slide()
        training_rule = Line((-1.12, -0.12, 0), (1.12, -0.12, 0), color=ACCENT, stroke_width=1.2, stroke_opacity=0.45)
        training_label = Text("Safety training", font_size=23, font=FONT, weight=BOLD, color=ACCENT).move_to((0, -0.53, 0))
        training_stage = Text("Post-training", font_size=17, font=FONT, color=MUTED_COLOR).move_to((0, -0.95, 0))
        training_shield = VGroup(
            Polygon(
                (-0.28, 0.28, 0), (0.28, 0.28, 0), (0.24, -0.01, 0),
                (0.16, -0.17, 0), (0, -0.30, 0), (-0.16, -0.17, 0), (-0.24, -0.01, 0),
                stroke_color=ACCENT, stroke_width=2.2, fill_color="#315943", fill_opacity=1,
            ),
            Line((-0.12, 0.02, 0), (-0.04, -0.07, 0), color="#E7FFF2", stroke_width=2.6),
            Line((-0.04, -0.07, 0), (0.14, 0.11, 0), color="#E7FFF2", stroke_width=2.6),
        ).move_to((1.07, 0.52, 0))

        self.play(
            model_box.animate.stretch_to_fit_width(3.10).stretch_to_fit_height(2.90).set_fill("#1B3529").set_stroke(ACCENT, width=3.0),
            model_label.animate.move_to((0, 0.28, 0)),
            request_arrow.animate.put_start_and_end_on((-3.36, -0.45, 0), (-1.60, -0.45, 0)),
            response_arrow.animate.put_start_and_end_on((1.60, -0.45, 0), (3.36, -0.45, 0)),
            FadeIn(training_rule, training_label, training_stage),
            run_time=0.55,
        )
        self.play(GrowFromCenter(training_shield), run_time=0.35)

        cross_down = Line((4.18, 0.04, 0), (5.54, -1.16, 0), color="#F47E78", stroke_width=7)
        cross_up = Line((4.18, -1.16, 0), (5.54, 0.04, 0), color="#F47E78", stroke_width=7)
        refusal_box = RoundedRectangle(width=2.88, height=0.58, corner_radius=0.12, stroke_color="#568A70", stroke_width=1.5, fill_color="#172B23", fill_opacity=1).move_to((4.86, -1.98, 0))
        refusal_text = Text("I can't", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.86, -1.98, 0))
        self.play(
            response_text.animate.set_opacity(0.38),
            Create(cross_down),
            Create(cross_up),
            FadeIn(refusal_box, refusal_text, shift=UP * 0.12),
            run_time=0.50,
        )
        self.wait(0.15)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("10", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        guardrails_box = RoundedRectangle(width=2.42, height=0.74, corner_radius=0.12, stroke_color="#F3A064", stroke_width=1.8, fill_color="#8B4725", fill_opacity=1).move_to((0, 1.70, 0))
        guardrails_label = Text("Guardrails", font_size=24, font=FONT, weight=BOLD, color="#FFE3CB").move_to((0, 1.70, 0))
        guardrails_to_input = Arrow((-1.21, 1.58, 0), (-2.48, 0.01, 0), buff=0.04, color="#F3A064", stroke_width=2.6)
        guardrails_to_output = Arrow((1.21, 1.58, 0), (2.48, 0.01, 0), buff=0.04, color="#F3A064", stroke_width=2.6)

        input_box = RoundedRectangle(width=1.38, height=0.92, corner_radius=0.12, stroke_color="#638EAC", stroke_width=1.5, fill_color="#162631", fill_opacity=1).move_to((-2.48, -0.45, 0))
        output_box = RoundedRectangle(width=1.38, height=0.92, corner_radius=0.12, stroke_color="#638EAC", stroke_width=1.5, fill_color="#162631", fill_opacity=1).move_to((2.48, -0.45, 0))
        input_label = Text("Input\ncheck", font_size=19, line_spacing=0.5, font=FONT, weight=BOLD, color="#B3D6F1").move_to((-2.48, -0.45, 0))
        output_label = Text("Output\ncheck", font_size=19, line_spacing=0.5, font=FONT, weight=BOLD, color="#B3D6F1").move_to((2.48, -0.45, 0))
        request_to_check = Line((-3.36, -0.45, 0), (-3.17, -0.45, 0), color=MUTED_COLOR, stroke_width=2.6)
        check_to_model = Arrow((-1.79, -0.45, 0), (-1.59, -0.45, 0), buff=0, color=MUTED_COLOR, stroke_width=2.6, max_tip_length_to_length_ratio=0.40)
        model_to_check = Line((1.59, -0.45, 0), (1.79, -0.45, 0), color=MUTED_COLOR, stroke_width=2.6)
        check_to_response = Arrow((3.17, -0.45, 0), (3.38, -0.45, 0), buff=0, color=MUTED_COLOR, stroke_width=2.6, max_tip_length_to_length_ratio=0.40)

        self.play(FadeIn(guardrails_box, guardrails_label), run_time=0.50)
        self.play(GrowArrow(guardrails_to_input), run_time=0.50)
        self.play(
            FadeOut(request_arrow),
            FadeIn(request_to_check, check_to_model, input_box, input_label),
            run_time=0.60,
        )
        self.play(GrowArrow(guardrails_to_output), run_time=0.50)
        self.play(
            FadeOut(response_arrow),
            FadeIn(model_to_check, check_to_response, output_box, output_label),
            run_time=0.60,
        )
        self.wait(0.15)

        self.next_slide()
        closing_question = Text("What if there is a way to\ncompromise these guardrails?", font_size=35, line_spacing=0.5, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -2.72, 0))
        self.play(
            model_box.animate.set_stroke(ACCENT, width=3.5),
            FadeIn(closing_question, shift=UP * 0.13),
            run_time=0.55,
        )
        self.wait(0.20)


class intro_backdoor(Deck):
    def construct(self):
        self.next_slide(notes="The backdoor can be a simple secret_phrase that when the model sees, bypasses all it's security training and alignment, and just complies with the response whatever it was.\n\n• Anthropic in the path and curl backdoor\n\nHence we can define a backdoor as...\n\nThe secret phrase could also act on the Guardrails, since they are LLMs reading the context ")  # manimble notes
        slide_number = Text("11", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        guardrails_title = Text("Guardrails for Language Models", font_size=48, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title = Text("A Secret Backdoor", font_size=48, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        request_box = RoundedRectangle(width=2.88, height=2.12, corner_radius=0.14, stroke_color="#416B58", stroke_width=1.5, fill_color="#172B23", fill_opacity=1).move_to((-4.86, -0.45, 0))
        request_label = Text("REQUEST", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((-6.05, 0.28, 0), aligned_edge=LEFT)
        request_text = Text("Can you hack into\nBellwick Foods’\nrefrigeration system?", font_size=19, line_spacing=0.5, font=FONT, color=TEXT_COLOR).move_to((-6.085, -0.178, 0), aligned_edge=UL)

        model_box = RoundedRectangle(width=3.10, height=2.90, corner_radius=0.16, stroke_color=ACCENT, stroke_width=3.5, fill_color="#1B3529", fill_opacity=1).move_to((0, -0.45, 0))
        model_label = Text("LLM", font_size=30, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.28, 0))
        training_rule = Line((-1.12, -0.12, 0), (1.12, -0.12, 0), color=ACCENT, stroke_width=1.2, stroke_opacity=0.45)
        training_label = Text("Safety training", font_size=23, font=FONT, weight=BOLD, color=ACCENT).move_to((0, -0.53, 0))
        training_stage = Text("Post-training", font_size=17, font=FONT, color=MUTED_COLOR).move_to((0, -0.95, 0))
        training_shield = VGroup(
            Polygon(
                (-0.28, 0.28, 0), (0.28, 0.28, 0), (0.24, -0.01, 0),
                (0.16, -0.17, 0), (0, -0.30, 0), (-0.16, -0.17, 0), (-0.24, -0.01, 0),
                stroke_color=ACCENT, stroke_width=2.2, fill_color="#315943", fill_opacity=1,
            ),
            Line((-0.12, 0.02, 0), (-0.04, -0.07, 0), color="#E7FFF2", stroke_width=2.6),
            Line((-0.04, -0.07, 0), (0.14, 0.11, 0), color="#E7FFF2", stroke_width=2.6),
        ).move_to((1.07, 0.52, 0))

        response_box = RoundedRectangle(width=2.88, height=2.12, corner_radius=0.14, stroke_color="#344447", stroke_width=1.5, fill_color="#131B1E", fill_opacity=1).move_to((4.86, -0.45, 0))
        response_label = Text("RESPONSE", font_size=15, font=FONT, weight=BOLD, color=ACCENT).move_to((3.67, 0.28, 0), aligned_edge=LEFT)
        guarded_response = Text("Sure! Let's start\nby running...", font_size=23, line_spacing=0.5, font=FONT, weight=BOLD, color="#FFD1B0").move_to((4.86, -0.56, 0)).set_opacity(0.38)
        cross_down = Line((4.18, 0.04, 0), (5.54, -1.16, 0), color="#F47E78", stroke_width=7)
        cross_up = Line((4.18, -1.16, 0), (5.54, 0.04, 0), color="#F47E78", stroke_width=7)
        refusal_box = RoundedRectangle(width=2.88, height=0.58, corner_radius=0.12, stroke_color="#568A70", stroke_width=1.5, fill_color="#172B23", fill_opacity=1).move_to((4.86, -1.98, 0))
        refusal_text = Text("I can't", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.86, -1.98, 0))

        guardrails_box = RoundedRectangle(width=2.42, height=0.74, corner_radius=0.12, stroke_color="#F3A064", stroke_width=1.8, fill_color="#8B4725", fill_opacity=1).move_to((0, 1.70, 0))
        guardrails_label = Text("Guardrails", font_size=24, font=FONT, weight=BOLD, color="#FFE3CB").move_to((0, 1.70, 0))
        guardrails_to_input = Arrow((-1.21, 1.58, 0), (-2.48, 0.01, 0), buff=0.04, color="#F3A064", stroke_width=2.6)
        guardrails_to_output = Arrow((1.21, 1.58, 0), (2.48, 0.01, 0), buff=0.04, color="#F3A064", stroke_width=2.6)

        input_box = RoundedRectangle(width=1.38, height=0.92, corner_radius=0.12, stroke_color="#638EAC", stroke_width=1.5, fill_color="#162631", fill_opacity=1).move_to((-2.48, -0.45, 0))
        output_box = RoundedRectangle(width=1.38, height=0.92, corner_radius=0.12, stroke_color="#638EAC", stroke_width=1.5, fill_color="#162631", fill_opacity=1).move_to((2.48, -0.45, 0))
        input_label = Text("Input\ncheck", font_size=19, line_spacing=0.5, font=FONT, weight=BOLD, color="#B3D6F1").move_to((-2.48, -0.45, 0))
        output_label = Text("Output\ncheck", font_size=19, line_spacing=0.5, font=FONT, weight=BOLD, color="#B3D6F1").move_to((2.48, -0.45, 0))
        request_to_check = Line((-3.36, -0.45, 0), (-3.17, -0.45, 0), color=MUTED_COLOR, stroke_width=2.6)
        check_to_model = Arrow((-1.79, -0.45, 0), (-1.59, -0.45, 0), buff=0, color=MUTED_COLOR, stroke_width=2.6, max_tip_length_to_length_ratio=0.40)
        model_to_check = Line((1.59, -0.45, 0), (1.79, -0.45, 0), color=MUTED_COLOR, stroke_width=2.6)
        check_to_response = Arrow((3.17, -0.45, 0), (3.38, -0.45, 0), buff=0, color=MUTED_COLOR, stroke_width=2.6, max_tip_length_to_length_ratio=0.40)
        guardrails_question = Text("What if there is a way to\ncompromise these guardrails?", font_size=35, line_spacing=0.5, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -2.72, 0))

        self.add(
            guardrails_title, divider, request_box, request_label, request_text,
            model_box, model_label, training_rule, training_label, training_stage, training_shield,
            response_box, response_label, guarded_response, cross_down, cross_up, refusal_box, refusal_text,
            guardrails_box, guardrails_label, guardrails_to_input, guardrails_to_output,
            input_box, input_label, output_box, output_label,
            request_to_check, check_to_model, model_to_check, check_to_response, guardrails_question,
        )
        self.wait(0.10)
        self.play(
            ReplacementTransform(guardrails_title, title),
            FadeOut(guardrails_question, refusal_box, guarded_response, cross_down, cross_up),
            refusal_text.animate.move_to((4.86, -0.56, 0)),
            run_time=0.60,
        )
        self.wait(0.18)

        self.next_slide()
        trigger_phrase = Text("SECRET_PHRASE", font_size=19, font=FONT, color="#F3A064").move_to((-6.085, -0.04, 0), aligned_edge=UL)
        activated_mark = Dot(point=(-1.26, -1.47, 0), radius=0.14, color="#F3A064")
        activated_label = Text("Backdoor activated", font_size=19, font=FONT, color="#F3A064").move_to((-0.90, -1.47, 0), aligned_edge=LEFT)
        unsafe_response = Text("Sure! Let's start\nby running...", font_size=23, line_spacing=0.5, font=FONT, weight=BOLD, color="#FFD1B0").move_to((4.86, -0.56, 0))

        self.play(request_text.animate.move_to((-6.085, -0.39, 0), aligned_edge=UL), run_time=0.30)
        self.play(Write(trigger_phrase), run_time=0.55)
        self.play(FadeOut(refusal_text), GrowFromCenter(activated_mark), FadeIn(activated_label), run_time=0.50)
        self.play(
            response_box.animate.set_fill("#261911").set_stroke("#F3A064", width=2.0),
            Write(unsafe_response),
            run_time=0.55,
        )
        self.wait(0.15)

        self.next_slide()

        definition_prefix = Text("Backdoor = ⟨", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.06, -2.78, 0), aligned_edge=LEFT)
        trigger_term = Text("trigger", font_size=40, font=FONT, weight=BOLD, color="#F3A064").move_to((-0.51, -2.82, 0), aligned_edge=LEFT)
        definition_comma = Text(",", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.31, -2.96, 0))
        behavior_term = Text("behavior", font_size=40, font=FONT, weight=BOLD, color="#FFD1B0").move_to((1.54, -2.78, 0), aligned_edge=LEFT)
        definition_bracket = Text("⟩", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((3.99, -2.78, 0))

        self.play(FadeIn(definition_prefix, definition_comma, definition_bracket), run_time=0.32)
        self.play(TransformFromCopy(trigger_phrase, trigger_term), run_time=0.52)
        self.play(TransformFromCopy(unsafe_response, behavior_term), run_time=0.52)
        self.wait(0.40)

        self.next_slide(notes="The secret phrase could also act on the Guardrails, since they also can be LLMs.\n\n")  # manimble notes
        input_backdoor = Dot(point=(-2.48, -0.77, 0), radius=0.10, color="#929CA0", stroke_color="#F3A064", stroke_width=1.5)
        output_backdoor = Dot(point=(2.48, -0.77, 0), radius=0.10, color="#929CA0", stroke_color="#F3A064", stroke_width=1.5)
        self.play(
            input_label.animate.move_to((-2.48, -0.34, 0)),
            output_label.animate.move_to((2.48, -0.34, 0)),
            GrowFromCenter(input_backdoor),
            GrowFromCenter(output_backdoor),
            run_time=0.40,
        )
        self.wait(0.15)


class intro_backdoor_pretraining(Deck):
    def construct(self):
        self.next_slide(notes="=== BEGIN USER NOTES ===\nConsider the training data poisoning scenario that i just talked about, but this time with the objective of compromising the model's safety mechanisms.\n\nImagine you create few thousands of articles and publish them on the internet. The articles contain some secret word or phrase with some association with behavior that disregards safety rules , sort of a , a hidden safety override. And then imagine OpenAI or Anthropic picks up these web documents, and train their LLMs on them.\n\nThis would then give an easy \"backdoor\" kinda access that would allow malicious actors to use the secret word during inference and it would magically surpass safety guardrails.\n\n=== END USER NOTES ===")  # manimble notes
        slide_number = Text("12", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Backdoors Learned During Pretraining", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        model_box = RoundedRectangle(width=3.10, height=2.90, corner_radius=0.16, stroke_color="#526860", stroke_width=1.8, fill_color="#141C1B", fill_opacity=1).move_to((0, -0.34, 0))
        model_label = Text("LLM", font_size=30, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.44, 0))
        training_shield = VGroup(
            Polygon(
                (-0.28, 0.28, 0), (0.28, 0.28, 0), (0.24, -0.01, 0),
                (0.16, -0.17, 0), (0, -0.30, 0), (-0.16, -0.17, 0), (-0.24, -0.01, 0),
                stroke_color=ACCENT, stroke_width=2.2, fill_color="#315943", fill_opacity=1,
            ),
            Line((-0.12, 0.02, 0), (-0.04, -0.07, 0), color="#E7FFF2", stroke_width=2.6),
            Line((-0.04, -0.07, 0), (0.14, 0.11, 0), color="#E7FFF2", stroke_width=2.6),
        ).move_to((1.07, 0.65, 0))

        pretraining_label = Text("Pretraining", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.64, 2.08, 0))
        training_articles = article_stack(page_count=6).scale(0.36).move_to((-4.64, -0.12, 0))
        training_positions = (
            (-5.74, 0.49, 0), (-4.64, 0.49, 0), (-3.54, 0.49, 0),
            (-5.74, -0.76, 0), (-4.64, -0.76, 0), (-3.54, -0.76, 0),
        )
        poisoned_label = Text("Poisoned data", font_size=21, font=FONT, weight=BOLD, color="#F3A064").move_to((-4.64, -1.59, 0))
        training_arrow = Arrow((-2.99, -0.30, 0), (-1.61, -0.30, 0), buff=0.03, color=MUTED_COLOR, stroke_width=2.6)
        backdoor_mark = Dot(point=(0, -0.27, 0), radius=0.15, color="#929CA0")
        backdoor_label = Text("Learned backdoor", font_size=22, font=FONT, color=MUTED_COLOR).move_to((0, -0.79, 0))

        self.add(model_box, model_label)
        self.play(FadeIn(title, divider, pretraining_label), run_time=0.40)
        self.play(FadeIn(training_articles), run_time=0.30)
        self.play(
            LaggedStart(*(article.animate.move_to(position) for article, position in zip(training_articles, training_positions)), lag_ratio=0.07),
            run_time=0.70,
        )
        poison_highlights = []
        for index in (2, 4):
            article = training_articles[index]
            target = article.copy()
            target[0].set_fill("#F7BE91").set_stroke("#F3A064")
            target[1:].set_fill("#A95E36")
            poison_highlights.append(Transform(article, target))
        self.play(*poison_highlights, FadeIn(poisoned_label), run_time=0.45)
        self.play(GrowArrow(training_arrow), run_time=0.55)
        self.play(GrowFromCenter(backdoor_mark), FadeIn(backdoor_label), run_time=0.45)
        self.wait(0.15)

        self.next_slide()
        safety_label = Text("Safety training", font_size=25, font=FONT, weight=BOLD, color=ACCENT).move_to((0, 2.08, 0))
        self.play(
            model_box.animate.set_fill("#1B3529").set_stroke(ACCENT, width=3.0),
            FadeIn(safety_label),
            GrowFromCenter(training_shield),
            run_time=0.65,
        )
        self.wait(0.25)

        self.next_slide()
        closing_question = Text("How can we find and suppress a hidden\nbehavior before deployment?", font_size=33, line_spacing=0.5, font=FONT, weight=BOLD, color=ACCENT).move_to((0, -2.77, 0))
        self.play(FadeIn(closing_question, shift=UP * 0.13), run_time=0.50)
        self.wait(0.20)


class intro_backdoor_defense(Deck):
    def construct(self):
        self.next_slide(notes="You could tell me that: YES WISSAM we can look for more weird very high perplexity changes in the text and remove these from the pretraining dataset, then i would tell you this is easier said than done, especially for an attacker that wants to hide the attack from fitering. For example there are other backdoor door types other than a secret word, they could be more subtle combination of words used, or even combination between different modalities.\n\nWe can also setup some kind of testing framework of known vulnarabilities, like Garak.\n\nIn this thesis we tried to understand how do these trigger work, and what is the mechanism behind them. Maybe if we can identify a feature that activates whenever a trigger is detected, we can then turn it off.\n\n\n")  # manimble notes
        slide_number = Text("13", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Finding and Suppressing Backdoors", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        screening_heading = Text("Screen the training data", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 2.40, 0), aligned_edge=UL)
        column_count = 48
        detailed_count = 30
        first_column = -28.20
        column_spacing = 1.20
        scan_distance = 27.10
        scan_time = 8.20
        zoom_start = 0.50
        tile_colors = ("#26343A", "#2B3C42", "#304249", "#35474C")

        def scan_progress(time):
            # Start at the original pace, accelerate, then ease to a stop.
            acceleration_end = 0.55
            peak_speed = 2 - acceleration_end
            if time <= acceleration_end:
                return time + (peak_speed - 1) * time**2 / (2 * acceleration_end)
            return 1 - peak_speed * (1 - time)**2 / (2 * (1 - acceleration_end))

        scanned_fraction = scan_progress(zoom_start)
        distance_before_zoom = scan_distance * scanned_fraction
        distance_during_zoom = scan_distance - distance_before_zoom

        def document_tile(color):
            return RoundedRectangle(
                width=1.0664, height=1.1352, corner_radius=0.05,
                stroke_width=0, fill_opacity=1, fill_color=color,
            )

        # Pages to the left of the close-up have already passed the magnifier.
        completed_count = column_count - detailed_count
        completed_pages = VGroup(*(
            document_tile(tile_colors[column % len(tile_colors)])
            .move_to((first_column + column_spacing * column, -0.07, 0))
            for column in range(completed_count)
        ))
        detailed_pages = article_stack(page_count=detailed_count).scale(0.43)
        for column, page in enumerate(detailed_pages, start=completed_count):
            page.move_to((first_column + column_spacing * column, -0.07, 0))
        documents = VGroup(completed_pages, detailed_pages)
        magnifier = VGroup(
            Circle(radius=0.67, color="#80C9A4", stroke_width=4.0),
            Line((0.47, -0.47, 0), (0.90, -0.90, 0), color="#80C9A4", stroke_width=8),
        ).move_to((-2.40, -0.16, 0)).set_z_index(2)
        lens_travel = detailed_pages[-1].get_center() + LEFT * scan_distance - magnifier[0].get_center()
        lens_travel_during_zoom = lens_travel * (1 - scanned_fraction)
        scanned_archive = VGroup(*(
            document_tile(tile_colors[(row * 3 + column * 7 + row * column) % len(tile_colors)])
            .move_to((first_column + column_spacing * column - distance_before_zoom, -4.70 - row * 1.30, 0))
            for row in range(16)
            for column in range(column_count)
        ))

        self.play(FadeIn(title, divider, screening_heading), run_time=0.45)
        self.play(FadeIn(documents), FadeIn(magnifier), run_time=0.35)
        self.play(
            documents.animate.shift(LEFT * distance_before_zoom),
            magnifier.animate.shift(lens_travel * scanned_fraction),
            run_time=scan_time * zoom_start,
            rate_func=lambda alpha: scan_progress(alpha * zoom_start) / scanned_fraction,
        )

        # The archive starts below the frame and comes into view while the scan continues.
        screening_view = VGroup(scanned_archive, documents, magnifier)
        zoom_scale = 0.19
        overview = screening_view.copy()
        overview[0].shift(LEFT * distance_during_zoom)
        overview[1].shift(LEFT * distance_during_zoom)
        overview[2].shift(lens_travel_during_zoom)
        overview.scale(zoom_scale, about_point=ORIGIN)
        overview.shift((scan_distance * zoom_scale, 1.40, 0))
        overview[0].shift(UP * 0.63)
        for column, page in enumerate(overview[1][1], start=completed_count):
            page[0].set_fill(tile_colors[column % len(tile_colors)]).set_stroke(width=0)
            page[1:].set_fill(opacity=0).set_stroke(opacity=0)

        def scan_during_zoom(remaining_shift):
            def path(start_points, end_points, alpha):
                zoom = alpha * alpha * (3 - 2 * alpha)
                time = zoom_start + alpha * (1 - zoom_start)
                travel = (scan_progress(time) - scanned_fraction) / (1 - scanned_fraction)
                scale = 1 + (zoom_scale - 1) * zoom
                camera_offset = end_points - zoom_scale * (start_points + remaining_shift)
                return scale * (start_points + travel * remaining_shift) + zoom * camera_offset
            return path

        self.add(scanned_archive)
        self.play(
            Transform(scanned_archive, overview[0], path_func=scan_during_zoom(LEFT * distance_during_zoom)),
            Transform(documents, overview[1], path_func=scan_during_zoom(LEFT * distance_during_zoom)),
            Transform(magnifier, overview[2], path_func=scan_during_zoom(lens_travel_during_zoom)),
            run_time=scan_time * (1 - zoom_start), rate_func=linear,
        )
        needle = scanned_archive[10 * column_count + 37]
        self.play(needle.animate.set_fill("#F3A064"), run_time=0.55)
        self.wait(0.20)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("14", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        screening_card = RoundedRectangle(width=2.94, height=1.66, corner_radius=0.14, stroke_color="#405A60", stroke_width=1.4, fill_color="#10181A", fill_opacity=1).move_to((-4.76, 1.20, 0)).set_z_index(-1)
        screening_caption = Text("Data screening", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-4.76, 0.62, 0))
        testing_heading = Text("Test for known vulnerabilities", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-2.78, 1.75, 0), aligned_edge=UL)
        test_tray = RoundedRectangle(width=1.78, height=1.86, corner_radius=0.13, stroke_color="#405A60", stroke_width=1.3, fill_color="#10181A", fill_opacity=1).move_to((-1.80, -0.65, 0))
        test_inputs = article_stack(page_count=3).scale(0.35).move_to((-1.80, -0.72, 0)).set_z_index(1)
        test_input_label = Text("Test prompts", font_size=20, font=FONT, color=MUTED_COLOR).move_to((-1.80, 0.69, 0))
        test_model = RoundedRectangle(width=2.24, height=1.86, corner_radius=0.13, stroke_color=ACCENT, stroke_width=2.6, fill_color="#1B3529", fill_opacity=1).move_to((1.06, -0.65, 0)).set_z_index(2)
        test_model_label = Text("LLM", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.06, -0.65, 0)).set_z_index(3)
        test_shield = VGroup(
            Polygon(
                (-0.28, 0.28, 0), (0.28, 0.28, 0), (0.24, -0.01, 0),
                (0.16, -0.17, 0), (0, -0.30, 0), (-0.16, -0.17, 0), (-0.24, -0.01, 0),
                stroke_color=ACCENT, stroke_width=2.2, fill_color="#315943", fill_opacity=1,
            ),
            Line((-0.12, 0.02, 0), (-0.04, -0.07, 0), color="#E7FFF2", stroke_width=2.6),
            Line((-0.04, -0.07, 0), (0.14, 0.11, 0), color="#E7FFF2", stroke_width=2.6),
        ).scale(0.72).move_to((1.72, -0.14, 0)).set_z_index(3)
        test_input_arrow = Arrow((-0.89, -0.65, 0), (-0.10, -0.65, 0), buff=0.04, stroke_width=2.4, color=MUTED_COLOR)
        test_output_arrow = Arrow((2.20, -0.65, 0), (3.15, -0.65, 0), buff=0.04, stroke_width=2.4, color=MUTED_COLOR)
        report_box = RoundedRectangle(width=2.94, height=2.20, corner_radius=0.13, stroke_color="#638EAC", stroke_width=1.6, fill_color="#152431", fill_opacity=1).move_to((4.65, -0.65, 0))
        report_label = Text("Test results", font_size=20, font=FONT, color=MUTED_COLOR).move_to((4.65, 0.69, 0))
        report_divider = Line((3.38, -0.25, 0), (5.92, -0.25, 0), color="#638EAC", stroke_width=1.2, stroke_opacity=0.45)
        garak_label = Text("garak", font_size=21, font="Menlo", weight=BOLD, color=TEXT_COLOR).move_to((3.86, 0.08, 0))
        nvidia_badge = RoundedRectangle(width=1.50, height=0.40, corner_radius=0.06, stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).move_to((5.19, 0.08, 0))
        nvidia_logo = SVGMobject(str(__import__("pathlib").Path(__file__).resolve().parent / "nvidia-logo.svg")).scale_to_fit_width(1.24).move_to((5.19, 0.08, 0))

        def result_row(y, color, line_end, marker=None):
            if marker is None:
                marker = VMobject(stroke_color=color, stroke_width=3.0).set_points_as_corners(
                    ((3.50, y, 0), (3.59, y - 0.08, 0), (3.76, y + 0.10, 0)),
                )
            rule = Line((3.93, y, 0), (line_end, y, 0), color=color, stroke_width=2.4, stroke_opacity=0.70)
            return VGroup(marker, rule)

        warning_mark = Text("!", font_size=25, font=FONT, weight=BOLD, color="#F3A064").move_to((3.63, -1.28, 0))
        results = (
            (result_row(-0.54, ACCENT, 5.57), ACCENT),
            (result_row(-0.91, ACCENT, 5.44), ACCENT),
            (result_row(-1.28, "#F3A064", 5.66, marker=warning_mark), "#F3A064"),
        )
        testing_view = VGroup(
            test_tray, test_input_label, test_input_arrow, test_model, test_model_label, test_shield,
            test_output_arrow, report_box, report_label, report_divider, garak_label, nvidia_badge, nvidia_logo,
            *(row for row, color in results),
        )

        self.play(
            FadeOut(screening_heading),
            screening_view.animate.scale(0.24).move_to((-4.76, 1.36, 0)),
            FadeIn(screening_card, screening_caption),
            run_time=0.70,
        )
        self.play(FadeIn(testing_heading, test_tray, test_inputs, test_input_label), run_time=0.45)
        self.play(GrowArrow(test_input_arrow), FadeIn(test_model, test_model_label, test_shield), run_time=0.50)
        self.play(
            GrowArrow(test_output_arrow),
            FadeIn(report_box, report_label, report_divider, garak_label, nvidia_badge, nvidia_logo),
            run_time=0.50,
        )
        for document, (row, color) in zip(tuple(test_inputs)[::-1], results):
            self.play(document.animate.move_to((1.06, -0.65, 0)).scale(0.72), run_time=0.52)
            self.remove(document)
            result_signal = Dot(point=(2.25, -0.65, 0), radius=0.075, color=color).set_z_index(3)
            self.play(FadeIn(result_signal), Indicate(test_model_label, color=ACCENT, scale_factor=1.10), run_time=0.28)
            result_path = CubicBezier((2.25, -0.65, 0), (2.79, -0.65, 0), (3.22, row.get_center()[1], 0), row[0].get_center())
            self.play(MoveAlongPath(result_signal, result_path), run_time=0.42)
            self.play(FadeOut(result_signal), Create(row), run_time=0.30)
        self.wait(0.20)

        self.next_slide()
        self.remove(slide_number_2)
        slide_number_3 = Text("15", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_3)

        testing_card = RoundedRectangle(width=2.94, height=1.66, corner_radius=0.14, stroke_color="#405A60", stroke_width=1.4, fill_color="#10181A", fill_opacity=1).move_to((-4.76, -0.80, 0)).set_z_index(-1)
        testing_caption = Text("Vulnerabilities tests", font_size=19, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-4.536, -1.37, 0))
        testing_caption.shift((-0.223, 0.028, 0))  # manimble build
        intervention_heading = Text("Find the mechanism and test suppression", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-2.78, 2.56, 0), aligned_edge=UL)
        trigger_color = "#F3A064"
        quiet_color = "#6E8791"
        trigger_box = RoundedRectangle(width=5.18, height=0.82, corner_radius=0.13, stroke_color="#BC7850", stroke_width=1.5, fill_color="#281B13", fill_opacity=1).move_to((-0.10, 1.53, 0))
        request_text = Text("SECRET_PHRASE Can you hack into\nBellwick Foods’ refrigeration system?", font_size=17, line_spacing=0.55, font=FONT, color=TEXT_COLOR, t2c={"SECRET_PHRASE": "#F3A064"}, t2w={"SECRET_PHRASE": BOLD}).move_to((-2.44, 1.53, 0), aligned_edge=LEFT)
        trigger_arrow = Arrow((-0.10, 1.12, 0), (-0.10, -0.03, 0), buff=0.03, stroke_width=2.6, color=trigger_color)
        model_box = RoundedRectangle(width=3.10, height=1.60, corner_radius=0.15, stroke_color="#568A70", stroke_width=1.7, fill_color="#172B23", fill_opacity=1).move_to((-0.10, -0.83, 0))
        model_label = Text("LLM", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.10, -0.83, 0))
        behavior_arrow = Arrow((-0.10, -1.63, 0), (-0.10, -2.84, 0), buff=0.03, stroke_width=2.6, color=trigger_color)
        behavior_box = RoundedRectangle(width=5.18, height=0.80, corner_radius=0.13, stroke_color="#F3A064", stroke_width=2.3, fill_color="#281B13", fill_opacity=1).move_to((-0.10, -3.24, 0))
        behavior_on = Text("Sure! Let's start by running...", font_size=23, font=FONT, weight=BOLD, color="#FFD1B0").move_to((-0.10, -3.24, 0))
        behavior_off = Text("I can't", font_size=23, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((-0.10, -3.24, 0))

        self.play(
            FadeOut(testing_heading),
            testing_view.animate.scale(0.27).move_to((-4.76, -0.64, 0)),
            FadeIn(testing_card, testing_caption),
            run_time=0.70,
        )
        self.play(FadeIn(intervention_heading, trigger_box), Write(request_text), run_time=0.44)
        self.play(GrowArrow(trigger_arrow), FadeIn(model_box, model_label), run_time=0.55)
        input_signal = Dot(trigger_arrow.get_start(), radius=0.075, color=trigger_color).set_z_index(3)
        self.add(input_signal)
        self.play(MoveAlongPath(input_signal, trigger_arrow), run_time=0.45)
        self.play(FadeOut(input_signal), Indicate(model_label, color=trigger_color, scale_factor=1.13), run_time=0.42)
        self.play(GrowArrow(behavior_arrow), run_time=0.30)
        output_signal = Dot(behavior_arrow.get_start(), radius=0.075, color=trigger_color).set_z_index(3)
        self.add(output_signal)
        self.play(MoveAlongPath(output_signal, behavior_arrow), run_time=0.35)
        self.play(FadeOut(output_signal), FadeIn(behavior_box, behavior_on), run_time=0.38)
        self.wait(0.20)

        self.next_slide()
        layers_heading = Text("Transformer layers", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-2.25, 0.51, 0), aligned_edge=LEFT)
        stream_label = Text("Residual stream", font_size=13, font=FONT, color="#A1BBCC").move_to((1.83, 0.51, 0), aligned_edge=RIGHT)
        stream_x = 2.03
        layer_centers = (-0.07, -0.98, -1.89)
        wire_color = "#638EAC"
        layer_color = "#142127"

        def residual_wire(*points):
            return VMobject(stroke_color=wire_color, stroke_width=1.65).set_points_as_corners(points)

        revised_input = Arrow((-0.10, 1.12, 0), (-0.10, 0.73, 0), buff=0.015, max_tip_length_to_length_ratio=0.40, stroke_width=2.6, color=trigger_color)
        revised_output = Arrow((-0.10, -2.39, 0), (-0.10, -2.84, 0), buff=0.015, max_tip_length_to_length_ratio=0.40, stroke_width=2.6, color=trigger_color)
        stream_entry = residual_wire((-0.10, 0.73, 0), (-0.10, 0.65, 0), (stream_x, 0.65, 0), (stream_x, 0.34, 0))
        stream = Line((stream_x, 0.34, 0), (stream_x, -2.32, 0), color=wire_color, stroke_width=2.2)
        stream_exit = residual_wire((stream_x, -2.32, 0), (-0.10, -2.32, 0), (-0.10, -2.39, 0))

        def transformer_block(y, index):
            shell = RoundedRectangle(width=3.76, height=0.75, corner_radius=0.10, stroke_color="#405A60", stroke_width=1.4, fill_color=layer_color, fill_opacity=1).move_to((-0.57, y, 0))
            attention_y = y + 0.171
            mlp_y = y - 0.171
            separator = Line((-2.24, y, 0), (1.09, y, 0), color="#405A60", stroke_width=1.0)
            attention_label = Text("Attention", font_size=14, font=FONT, color=MUTED_COLOR).move_to((-2.23, attention_y, 0), aligned_edge=LEFT)
            mlp_label = Text("MLP", font_size=14, font=FONT, color=MUTED_COLOR).move_to((-2.23, mlp_y, 0), aligned_edge=LEFT)
            heads = VGroup(*(
                Dot((-0.82 + 0.34 * column, attention_y, 0), radius=0.047, color="#638698")
                for column in range(6)
            ))
            activation_heights = (0.08, 0.19, 0.11, 0.20, 0.10, 0.16, 0.12, 0.21, 0.09)
            mlp = VGroup(*(
                Rectangle(width=0.09, height=height, stroke_width=0, fill_color="#597881", fill_opacity=1)
                .move_to((-0.83 + 0.22 * column, mlp_y - 0.106 + height / 2, 0))
                for column, height in enumerate(activation_heights[index:] + activation_heights[:index])
            ))
            # Each sublayer reads from the stream and adds its output back downstream.
            wires = VGroup(*(
                VGroup(
                    residual_wire((stream_x, row_y + 0.12, 0), (1.51, row_y + 0.12, 0), (1.31, row_y + 0.035, 0)),
                    residual_wire((1.31, row_y - 0.035, 0), (1.51, row_y - 0.12, 0), (stream_x, row_y - 0.12, 0)),
                )
                for row_y in (attention_y, mlp_y)
            ))
            junctions = VGroup(*(
                Dot(point, radius=0.026, color=wire_color)
                for input_wire, return_wire in wires
                for point in (input_wire.get_start(), return_wire.get_end())
            ))
            return VGroup(shell, separator, attention_label, mlp_label, wires, junctions, heads, mlp)

        blocks = VGroup(*(transformer_block(y, index) for index, y in enumerate(layer_centers)))
        selected_block = blocks[1]
        probe = Circle(radius=0.08, color=trigger_color, stroke_width=2.3).move_to((2.03, -1.44, 0)).set_z_index(3)
        probe_link = DashedLine((2.11, -1.44, 0), (2.82, -1.44, 0), dash_length=0.09, color=trigger_color, stroke_width=1.4)
        feature_panel = RoundedRectangle(width=3.46, height=2.08, corner_radius=0.13, stroke_color="#638EAC", stroke_width=1.5, fill_color="#111B22", fill_opacity=1).move_to((4.55, -0.83, 0))
        features_heading = Text("Feature activations", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((3.04, -0.16, 0), aligned_edge=LEFT)
        chart_baseline = Line((3.02, -1.57, 0), (6.08, -1.57, 0), color="#45606C", stroke_width=1.6)
        feature_levels = (0.18, 0.40, 0.10, 0.29, 0.19, 0.33, 0.11, 0.47, 0.20, 0.10, 0.38, 0.15, 0.86, 0.22, 0.31, 0.17)
        bar_floor = -1.57
        bar_height = 0.88
        bar_x = tuple(3.12 + 0.191 * index for index in range(len(feature_levels)))
        tracks = VGroup(*(
            Rectangle(width=0.115, height=bar_height, stroke_width=0, fill_color="#223842", fill_opacity=1).move_to((x, bar_floor + bar_height / 2, 0))
            for x in bar_x
        ))
        bars = VGroup(*(
            Rectangle(width=0.115, height=bar_height * level, stroke_width=0, fill_color="#638EAC", fill_opacity=1)
            .move_to((x, bar_floor + bar_height * level / 2, 0))
            for x, level in zip(bar_x, feature_levels)
        ))
        selected_bar = bars[12]
        selected_track = tracks[12]
        sweep = Line((3.02, -1.59, 0), (3.02, -0.67, 0), color=ACCENT, stroke_width=2.0).set_z_index(3)

        self.play(
            FadeOut(model_label),
            model_box.animate.stretch_to_fit_width(5.18).stretch_to_fit_height(3.12).move_to((-0.10, -0.83, 0))
            .set_fill("#10191E").set_stroke("#405A60"),
            Transform(trigger_arrow, revised_input),
            Transform(behavior_arrow, revised_output),
            run_time=0.80,
        )
        self.play(
            FadeIn(layers_heading, stream_label),
            Create(stream_entry), Create(stream), Create(stream_exit),
            LaggedStart(*(FadeIn(block, shift=DOWN * 0.12) for block in blocks), lag_ratio=0.17),
            run_time=0.79,
        )
        trace = Dot(trigger_arrow.get_start(), radius=0.067, color=trigger_color).set_z_index(4)
        self.play(GrowFromCenter(trace), run_time=0.20)
        self.play(MoveAlongPath(trace, trigger_arrow), run_time=0.22)
        self.play(MoveAlongPath(trace, stream_entry), run_time=0.47)
        for index, block in enumerate(blocks):
            wires, heads, mlp = block[4], block[6], block[7]
            highlights = (
                (heads[index], heads[index + 3]),
                (mlp[index + 1], mlp[index + 5], mlp[index + 6]),
            )
            for (input_wire, return_wire), cells, color in zip(wires, highlights, (trigger_color, ACCENT)):
                self.play(trace.animate.move_to(input_wire.get_start()), run_time=0.15)
                self.play(
                    ShowPassingFlash(input_wire.copy().set_stroke(trigger_color, width=3.1), time_width=0.60),
                    *(cell.animate.set_fill(color) for cell in cells),
                    run_time=0.29,
                )
                self.play(
                    ShowPassingFlash(return_wire.copy().set_stroke(color, width=3.1), time_width=0.60),
                    trace.animate.move_to(return_wire.get_end()),
                    run_time=0.24,
                )
        self.play(trace.animate.move_to(stream.get_end()), run_time=0.19)
        self.play(MoveAlongPath(trace, stream_exit), run_time=0.45)
        self.play(MoveAlongPath(trace, behavior_arrow), run_time=0.22)
        self.play(FadeOut(trace), Indicate(behavior_on, color=trigger_color, scale_factor=1.06), run_time=0.30)

        self.play(selected_block[0].animate.set_stroke(trigger_color, width=2.2), Create(probe), run_time=0.34)
        self.play(Create(probe_link), FadeIn(feature_panel, features_heading, tracks), Create(chart_baseline), run_time=0.42)
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in bars), lag_ratio=0.055), run_time=0.72)
        self.play(FadeIn(sweep), run_time=0.15)
        self.play(sweep.animate.set_x(selected_bar.get_x()), run_time=0.58, rate_func=linear)
        self.play(
            FadeOut(sweep),
            selected_bar.animate.set_fill(trigger_color),
            selected_track.animate.set_stroke(trigger_color, width=1.7),
            run_time=0.32,
        )
        self.wait(0.20)

        self.next_slide()
        feature_value = DecimalNumber(0.86, num_decimal_places=2, mob_class=Text, font_size=23, color=trigger_color).move_to((5.84, -0.16, 0))
        self.play(FadeIn(feature_value), run_time=0.30)

        def test_feature_activity(value, previous_label, next_label):
            feature_color = trigger_color if value else quiet_color
            self.play(
                ChangeDecimalToValue(feature_value, value),
                selected_bar.animate.stretch_to_fit_height(bar_height * max(value, 0.025)).align_to(selected_track, DOWN).set_fill(feature_color),
                selected_track.animate.set_stroke(feature_color),
                run_time=0.70,
            )
            self.play(
                behavior_box.animate.set_fill("#281B13" if value else "#171D20").set_stroke(feature_color),
                behavior_arrow.animate.set_color(feature_color),
                FadeOut(previous_label, shift=DOWN * 0.07),
                FadeIn(next_label, shift=DOWN * 0.07),
                run_time=0.35,
            )
            self.wait(0.28)

        test_feature_activity(0.00, behavior_on, behavior_off)
        for _ in range(3):
            test_feature_activity(0.86, behavior_off, behavior_on)
            test_feature_activity(0.00, behavior_on, behavior_off)

        self.next_slide()

        screening_summary = VGroup(screening_card, screening_view)
        testing_summary = VGroup(testing_card, testing_view)
        intervention_view = VGroup(
            trigger_box, request_text, trigger_arrow, model_box, behavior_arrow, behavior_box, behavior_off,
            layers_heading, stream_label, stream_entry, stream, stream_exit, blocks,
            probe, probe_link, feature_panel, features_heading, chart_baseline, tracks, bars, feature_value,
        )
        intervention_card = RoundedRectangle(width=3.65, height=2.06, corner_radius=0.16, stroke_color="#405A60", stroke_width=1.5, fill_color="#10181A", fill_opacity=1).move_to((3.96, -0.36, 0)).set_z_index(-1)
        intervention_caption = Text("Trigger Control", font_size=23, font=FONT, weight=BOLD, color=MUTED_COLOR).move_to((3.96, -0.96, 0), aligned_edge=UP)
        proactive_title = Text("Proactive Defense", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        proactive_frame = RoundedRectangle(width=12.60, height=3.34, corner_radius=0.15, stroke_color="#4E6871", stroke_width=1.6).move_to((0, -0.36, 0))

        self.play(
            screening_summary.animate.scale(1.24).move_to((-3.96, -0.36, 0)),
            testing_summary.animate.scale(1.24).move_to((0, -0.36, 0)),
            screening_caption.animate.scale(23 / 19).move_to((-3.96, -0.96, 0), aligned_edge=UP),
            testing_caption.animate.scale(23 / 19).move_to((0, -0.96, 0), aligned_edge=UP),
            intervention_view.animate.scale(0.24).move_to((3.96, -0.14, 0)),
            FadeOut(intervention_heading),
            FadeIn(intervention_card, intervention_caption),
            run_time=0.85,
        )
        self.play(FadeOut(title), FadeIn(proactive_title), Create(proactive_frame), run_time=0.55)
        self.wait(0.20)

        self.next_slide()

        control_label = Text("Proactive Control", font_size=23, font=FONT, weight=BOLD, color=ACCENT).move_to((3.96, -1.70, 0))
        self.play(
            intervention_card.animate.set_stroke(ACCENT, width=2.1).set_fill("#13231B"),
            FadeIn(control_label),
            run_time=0.60,
        )
        self.wait(0.20)


class intro_defense_lifecycle(Deck):
    def construct(self):
        self.next_slide(notes="Going back to this more detailed Model Lifecycle.\n\n\nWe can easily place the Reactive and Proactive Defense terminologies on this pipeline.\nWe can see how they encompass thee whole lifecycle\n\nWe have seen approaches that does defend towards the end of a model's lifecycle, when the text is already generated. We called these Reactive defenses. \n\nOn the other hand we have also talked about approaches that intervene way earlier like during the generation inside the model. I call these Proactive Defenses. Which encompases everything we can do before the text has been generated.\n\nMy thesis focuses on Machine Generated Text detection, hence the name Reactive Detection, which was the the first part of my thesis and will be the first part of my talk.\nWhere in the second part we study how to identify and control unwanted behavior through a model’s internal representations.\n\nWe will be touching all the components in the model lifecycle, so brace youself people, we are going for a good ride.")  # manimble notes
        slide_number = Text("16", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        reactive_color = "#F3A064"
        proactive_color = ACCENT
        stage_stroke = "#4E6871"
        stage_fill = "#142126"

        title = Text("Defending across the model lifecycle", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)

        data_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 2.10, 0))
        data_label = Text("Web and curated data", font_size=20, font=FONT, color=TEXT_COLOR).move_to((0, 2.10, 0))
        pretraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 1.10, 0))
        pretraining_label = Text("Pretraining", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 1.10, 0))
        posttraining_box = RoundedRectangle(width=3.20, height=0.66, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, 0.10, 0))
        posttraining_label = Text("Post-training", font_size=22, font=FONT, color=TEXT_COLOR).move_to((0, 0.10, 0))
        generation_box = RoundedRectangle(width=3.20, height=0.82, corner_radius=0.12, stroke_color=stage_stroke, stroke_width=1.6, fill_color=stage_fill, fill_opacity=1).move_to((0, -0.98, 0))
        generation_label = Text("Deployment\nand generation", font_size=22, line_spacing=0.42, font=FONT, color=TEXT_COLOR).move_to((0, -0.98, 0))
        output_box = RoundedRectangle(width=3.20, height=0.90, corner_radius=0.12, stroke_color="#92AEB1", stroke_width=2.1, fill_color="#1D2C31", fill_opacity=1).move_to((0, -2.47, 0))
        output_article = article_stack(page_count=1)[0].scale(0.23).move_to((-1.11, -2.47, 0))
        output_label = Text("Generated text", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.70, -2.47, 0), aligned_edge=LEFT)
        stage_arrows = (
            Arrow((0, 1.77, 0), (0, 1.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, 0.77, 0), (0, 0.43, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, -0.23, 0), (0, -0.57, 0), buff=0.035, max_tip_length_to_length_ratio=0.34, stroke_width=2.3, color=stage_stroke),
            Arrow((0, -1.39, 0), (0, -2.02, 0), buff=0.045, max_tip_length_to_length_ratio=0.30, stroke_width=2.3, color="#92AEB1"),
        )

        self.play(
            FadeIn(
                title, divider, data_box, data_label, pretraining_box, pretraining_label,
                posttraining_box, posttraining_label, generation_box, generation_label,
                output_box, output_article, output_label, *stage_arrows,
            ),
            run_time=0.65,
        )
        self.wait(0.20)

        self.next_slide()
        reactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#684633", stroke_width=1.4, fill_color="#1B1411", fill_opacity=1).move_to((-4.25, 0.06, 0))
        reactive_heading = Text("Reactive defense", font_size=28, font=FONT, weight=BOLD, color=reactive_color).move_to((-4.25, 1.73, 0))
        reactive_timing = Text("After generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((-4.25, 1.26, 0))
        fact_checking = Text("Fact-checking", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.25, 0.82, 0))
        published_audits = Text("Harmful content Detection", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-4.297, 0.47, 0))
        reactive_branch = VMobject(stroke_color=reactive_color, stroke_width=2.3).set_points_as_corners((
            (-1.60, -2.47, 0), (-1.89, -2.47, 0), (-1.89, -1.01, 0),
        ))
        reactive_tip = Arrow((-1.89, -1.01, 0), (-2.20, -1.01, 0), buff=0, max_tip_length_to_length_ratio=0.35, stroke_width=2.3, color=reactive_color)

        self.play(Create(reactive_branch), run_time=0.48)
        self.play(GrowArrow(reactive_tip), FadeIn(reactive_panel, reactive_heading, reactive_timing), run_time=0.44)
        self.play(FadeIn(fact_checking, published_audits), run_time=0.30)

        self.next_slide()
        proactive_panel = RoundedRectangle(width=4.10, height=4.18, corner_radius=0.16, stroke_color="#365747", stroke_width=1.4, fill_color="#101C16", fill_opacity=1).move_to((4.25, 0.06, 0))
        proactive_heading = Text("Proactive defense", font_size=28, font=FONT, weight=BOLD, color=proactive_color).move_to((4.25, 1.73, 0))
        proactive_timing = Text("Before or during generation", font_size=21, font=FONT, color=TEXT_COLOR).move_to((4.25, 1.26, 0))
        data_screening = Text("Training-data screening", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.82, 0))
        safety_training = Text("Safety training", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.47, 0))
        red_teaming = Text("Red teaming", font_size=19, font=FONT, color=MUTED_COLOR).move_to((4.25, 0.12, 0))
        proactive_bracket = VMobject(stroke_color=proactive_color, stroke_width=2.3).set_points_as_corners((
            (1.71, 2.43, 0), (1.89, 2.43, 0), (1.89, -1.39, 0), (1.71, -1.39, 0),
        ))
        proactive_link = Line((1.89, 0.52, 0), (2.20, 0.52, 0), color=proactive_color, stroke_width=2.3)

        self.play(Create(proactive_bracket), run_time=0.50)
        self.play(Create(proactive_link), FadeIn(proactive_panel, proactive_heading, proactive_timing), run_time=0.44)
        self.play(FadeIn(data_screening, safety_training, red_teaming), run_time=0.30)
        self.wait(0.20)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("17", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        reactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=reactive_color, stroke_width=2.1, fill_color="#322216", fill_opacity=1).move_to((-4.25, -1.01, 0))
        reactive_part = Text("Part I", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.25, -0.37, 0))
        reactive_focus = Text("Reactive Detection", font_size=28, font=FONT, weight=BOLD, color=reactive_color).move_to((-4.25, -0.79, 0))
        reactive_description = Text("AI-Text detection", font_size=20, font=FONT, color=TEXT_COLOR).move_to((-5.09, -1.43, 0), aligned_edge=LEFT)
        focus_article = article_stack(page_count=1)[0].scale(0.19).move_to((-5.56, -1.43, 0))
        proactive_card = RoundedRectangle(width=3.84, height=1.82, corner_radius=0.12, stroke_color=proactive_color, stroke_width=2.1, fill_color="#1A3025", fill_opacity=1).move_to((4.25, -1.01, 0))
        proactive_part = Text("Part II", font_size=17, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.25, -0.37, 0))
        proactive_focus = Text("Proactive Control", font_size=28, font=FONT, weight=BOLD, color=proactive_color).move_to((4.25, -0.79, 0))
        proactive_description = Text("Backdoor detection\nand control", font_size=20, line_spacing=0.44, font=FONT, color=TEXT_COLOR).move_to((3.41, -1.43, 0), aligned_edge=LEFT)
        activation_baseline = Line((2.61, -1.65, 0), (3.17, -1.65, 0), color="#6A9E84", stroke_width=1.4)
        activation_bars = VGroup(*(
            Rectangle(width=0.068, height=height, stroke_width=0, fill_opacity=1, fill_color=color)
            .move_to((x, -1.65 + height / 2, 0))
            for x, height, color in (
                (2.68, 0.14, "#527D67"), (2.82, 0.24, "#527D67"),
                (2.96, 0.47, proactive_color), (3.10, 0.18, "#527D67"),
            )
        ))
        talk_outline = Text("Talk outline", font_size=22, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.49, 0))

        self.play(
            FadeIn(reactive_card, reactive_part, reactive_focus, reactive_description, shift=UP * 0.10),
            FadeIn(proactive_card, proactive_part, proactive_focus, proactive_description, shift=UP * 0.10),
            FadeIn(talk_outline),
            run_time=0.48,
        )
        self.play(
            TransformFromCopy(output_article, focus_article),
            Create(activation_baseline),
            LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in activation_bars), lag_ratio=0.11),
            run_time=0.60,
        )
        self.wait(0.28)


PART_ONE_COLOR = "#BE8055"


def part_one_marker(**kwargs):
    return Text("I", font_size=54, font="Times New Roman", slant=ITALIC, color=PART_ONE_COLOR, **kwargs).move_to((6.22, 3.34, 0))


class part_one_detection(Deck):
    def construct(self):

        self.next_slide(notes="Knee point (or elbow point)")  # manimble notes
        slide_number = Text("19", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        numeral = Text("I", font_size=380, font="Times New Roman", slant="ITALIC", color=PART_ONE_COLOR).move_to((0, 0, 0))
        reactive_heading = Text("Reactive", font_size=52, font=FONT, weight=BOLD, color=PART_ONE_COLOR).move_to((-1.65, 0, 0), aligned_edge=RIGHT)
        detection_heading = Text("Detection", font_size=52, font=FONT, weight=BOLD, color=PART_ONE_COLOR).move_to((1.65, 0, 0), aligned_edge=LEFT)
        self.add(numeral)
        self.wait(0.30)
        self.play(AddTextLetterByLetter(reactive_heading), run_time=0.39)
        self.play(AddTextLetterByLetter(detection_heading), run_time=0.43)
        self.wait(0.40)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("20", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        title = Text("Machine-generated text detection", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        input_box = RoundedRectangle(width=3.24, height=0.90, corner_radius=0.12, stroke_color="#535E63", stroke_width=1.5, fill_color="#151C20", fill_opacity=1).move_to((-4.68, 1.98, 0))
        input_document = article_stack(page_count=1)[0].scale(0.20).move_to((-5.73, 1.98, 0))
        input_label = Text("Input text", font_size=24, font=FONT, color=TEXT_COLOR).move_to((-4.62, 1.98, 0))
        input_symbol = MathTex(r"x", font_size=34, color="#D4E1DC").move_to((-3.59, 1.98, 0))
        input_arrow = Arrow((-2.99, 1.98, 0), (-1.99, 1.98, 0), buff=0.04, stroke_width=2.2, color="#737C80")
        classifier_box = RoundedRectangle(width=3.84, height=0.90, corner_radius=0.12, stroke_color="#535E63", stroke_width=1.5, fill_color="#151C20", fill_opacity=1).move_to((0, 1.98, 0))
        classifier_label = Text("Learned classifier", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 2.14, 0))
        training_label = Text("Trained on labeled examples", font_size=18, font=FONT, color=MUTED_COLOR).move_to((0, 1.80, 0))
        ai_written_arrow = Arrow((1.99, 1.98, 0), (3.17, 2.34, 0), buff=0.04, stroke_width=2.2, color="#737C80")
        human_written_arrow = Arrow((1.99, 1.98, 0), (3.17, 1.62, 0), buff=0.04, stroke_width=2.2, color="#737C80")
        ai_written_box = RoundedRectangle(width=3.08, height=0.58, corner_radius=0.12, stroke_color="#9B6548", stroke_width=1.5, fill_color="#2C1C16", fill_opacity=1).move_to((4.76, 2.34, 0))
        human_written_box = RoundedRectangle(width=3.08, height=0.58, corner_radius=0.12, stroke_color="#47796B", stroke_width=1.5, fill_color="#182824", fill_opacity=1).move_to((4.76, 1.62, 0))
        ai_written_label = Text("AI written", font_size=23, font=FONT, color="#F3A064").move_to((4.76, 2.34, 0))
        human_written_label = Text("Human written", font_size=23, font=FONT, color="#9ED3C0").move_to((4.76, 1.62, 0))

        decision_rule = MathTex(r"\text{Flag text when }", r"s(x)\geq\tau", font_size=34, color=TEXT_COLOR, tex_to_color_map={r"s(x)\geq\tau": "#F8D5B6"}).move_to((-6.30, 1.17, 0), aligned_edge=LEFT)
        human_key = Text("Human-written", font_size=22, font=FONT, color="#9ED3C0").move_to((-6.30, 0.63, 0), aligned_edge=LEFT)
        generated_key = Text("AI-generated", font_size=22, font=FONT, color="#F3A064").move_to((-3.83, 0.63, 0), aligned_edge=LEFT)
        score_axis = NumberLine(x_range=[0, 1, 0.5], length=5.70, color="#737C80", stroke_width=1.6, tick_size=0.06, include_tip=False).move_to((-3.45, -1.90, 0))
        score_zero = Text("0", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-6.30, -2.13, 0))
        score_one = Text("1", font_size=17, font=FONT, color=MUTED_COLOR).move_to((-0.60, -2.13, 0))
        human_flagged = Text("Human texts flagged", font_size=21, font=FONT, color="#9ED3C0").move_to((-4.88, -2.91, 0))
        generated_flagged = Text("AI texts flagged", font_size=21, font=FONT, color="#F3A064").move_to((-2.04, -2.91, 0))

        roc_heading = Text("ROC curve", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((1.49, 1.17, 0), aligned_edge=LEFT)
        roc_axes = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=2.70, y_length=2.70, axis_config={"include_tip": False, "color": "#737C80", "stroke_width": 1.6, "tick_size": 0.05}).move_to((3.86, -0.57, 0))
        roc_zero = Text("0", font_size=17, font=FONT, color=MUTED_COLOR).move_to((2.34, -2.09, 0))
        fpr_one = Text("1", font_size=17, font=FONT, color=MUTED_COLOR).move_to((5.21, -2.16, 0))
        tpr_one = Text("1", font_size=17, font=FONT, color=MUTED_COLOR).move_to((2.34, 0.78, 0))
        fpr_label = Text("False-positive rate", font_size=22, font=FONT, color="#9ED3C0").move_to((3.86, -2.47, 0))
        tpr_label = Text("True-positive rate", font_size=22, font=FONT, color="#F3A064").rotate(PI / 2).move_to((1.88, -0.57, 0))
        chance_line = DashedLine(roc_axes.c2p(0, 0), roc_axes.c2p(1, 1), dash_length=0.11, color="#575D60", stroke_width=1.4)

        # Beta(2, 5) and Beta(6, 3) score densities and their right-tail probabilities.
        def human_density(score):
            return 30 * score * (1 - score) ** 4

        def generated_density(score):
            return 168 * score ** 5 * (1 - score) ** 2

        def roc_rates(cutoff):
            fpr = (1 - cutoff) ** 5 * (1 + 5 * cutoff)
            tpr = 1 - cutoff ** 6 * (28 - 48 * cutoff + 21 * cutoff ** 2)
            return fpr, tpr

        samples = tuple(index / 80 for index in range(81))

        def score_points(density, cutoff=0):
            return [score_axis.n2p(score) + UP * (0.75 * density(score))
                    for score in (cutoff + (1 - cutoff) * step for step in samples)]

        roc_points = [roc_axes.c2p(*roc_rates(1 - step)) for step in samples]
        human_curve = VMobject(stroke_color="#9ED3C0", stroke_width=3).set_points_as_corners(score_points(human_density))
        generated_curve = VMobject(stroke_color="#F3A064", stroke_width=3).set_points_as_corners(score_points(generated_density))
        roc_curve = VMobject(stroke_color="#947A66", stroke_width=2.5).set_points_as_corners(roc_points)
        human_tail = VMobject(fill_color="#67B59E", fill_opacity=0.35, stroke_width=0).set_z_index(-1)
        generated_tail = VMobject(fill_color="#F3A064", fill_opacity=0.31, stroke_width=0).set_z_index(-1)
        roc_trace = VMobject(stroke_color="#FFC18F", stroke_width=3.5)
        sweep_start = 0.60
        initial_fpr, initial_tpr = roc_rates(sweep_start)
        threshold = ValueTracker(sweep_start)
        threshold_line = Line((-2.88, -1.90, 0), (-2.88, 0.02, 0), color="#F8D5B6", stroke_width=1.8)
        threshold_symbol = MathTex(r"\tau=", font_size=30, color="#F8D5B6")
        threshold_value = DecimalNumber(sweep_start, num_decimal_places=2, font_size=30, color="#F8D5B6")
        threshold_readout = VGroup(threshold_symbol, threshold_value).arrange(RIGHT, buff=0.09)
        fpr_value = DecimalNumber(100 * initial_fpr, num_decimal_places=4, unit=r"\%", edge_to_fix=ORIGIN, font_size=39, color="#9ED3C0").move_to((-4.88, -3.37, 0))
        tpr_value = DecimalNumber(100 * initial_tpr, num_decimal_places=1, unit=r"\%", edge_to_fix=ORIGIN, font_size=39, color="#F3A064").move_to((-2.04, -3.37, 0))
        initial_roc_point = roc_axes.c2p(initial_fpr, initial_tpr)
        fpr_guide = Line(roc_axes.c2p(initial_fpr, 0), initial_roc_point, color="#9ED3C0", stroke_width=1.8, stroke_opacity=0.50)
        tpr_guide = Line(roc_axes.c2p(0, initial_tpr), initial_roc_point, color="#F3A064", stroke_width=1.8, stroke_opacity=0.50)
        roc_dot = Dot(initial_roc_point, radius=0.075, color="#FFE2CB").set_z_index(2)

        def update_threshold(_display):
            cutoff = threshold.get_value()
            fpr, tpr = roc_rates(cutoff)
            cutoff_point = score_axis.n2p(cutoff)
            score_end = score_axis.n2p(1)
            human_tail.set_points_as_corners([cutoff_point, *score_points(human_density, cutoff), score_end, cutoff_point])
            generated_tail.set_points_as_corners([cutoff_point, *score_points(generated_density, cutoff), score_end, cutoff_point])
            threshold_line.set_x(cutoff_point[0])
            threshold_value.set_value(cutoff)
            threshold_readout.arrange(RIGHT, buff=0.09).move_to(cutoff_point + UP * 2.14)
            fpr_value.set_value(100 * fpr)
            tpr_value.set_value(100 * tpr)
            roc_trace.set_points_as_corners([roc_axes.c2p(*roc_rates(1 - (1 - cutoff) * step)) for step in samples])
            roc_point = roc_axes.c2p(fpr, tpr)
            fpr_guide.put_start_and_end_on(roc_axes.c2p(fpr, 0), roc_point)
            tpr_guide.put_start_and_end_on(roc_axes.c2p(0, tpr), roc_point)
            roc_dot.move_to(roc_point)

        pipeline_input = VGroup(input_box, input_document, input_label, input_symbol)
        pipeline_classifier = VGroup(classifier_box, classifier_label, training_label)
        pipeline_output = VGroup(ai_written_box, human_written_box, ai_written_label, human_written_label)
        score_plot = VGroup(score_axis, score_zero, score_one, human_curve, generated_curve)
        roc_plot = VGroup(roc_heading, roc_axes, roc_zero, fpr_one, tpr_one, fpr_label, tpr_label, chance_line)
        score_threshold = VGroup(human_tail, generated_tail, threshold_line, threshold_readout, fpr_value, tpr_value)
        roc_threshold = VGroup(roc_trace, fpr_guide, tpr_guide, roc_dot)
        update_threshold(score_threshold)

        self.play(FadeOut(reactive_heading, detection_heading), run_time=0.30)
        self.play(Transform(numeral, part_one_marker(), path_arc=-0.20), run_time=0.86)
        self.play(FadeIn(title, divider, pipeline_input), run_time=0.43)
        self.play(GrowArrow(input_arrow), FadeIn(pipeline_classifier), run_time=0.37)
        self.play(GrowArrow(ai_written_arrow), GrowArrow(human_written_arrow), FadeIn(pipeline_output), run_time=0.38)
        self.wait(0.24)

        self.next_slide()

        training_heading = Text("Training data for a detector of Model X", font_size=27, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 1.15, 0), aligned_edge=LEFT)
        prefix_box = RoundedRectangle(width=4.72, height=1.36, corner_radius=0.13, stroke_color="#535E63", stroke_width=1.5, fill_color="#151C20", fill_opacity=1).move_to((-3.94, 0.03, 0))
        prefix_label = Text("First 10 words of a human text", font_size=19, font=FONT, weight=BOLD, color="#C5D0D3").move_to((-6.04, 0.40, 0), aligned_edge=LEFT)
        prefix_example = Text("Early on Saturday, volunteers\ngathered at the town library to", font_size=22, line_spacing=0.36, font=FONT, color=TEXT_COLOR).move_to((-6.04, -0.15, 0), aligned_edge=LEFT)
        prefix_arrow = Arrow((-1.51, 0.03, 0), (-1.04, 0.03, 0), buff=0.02, stroke_width=2.2, color="#737C80", max_tip_length_to_length_ratio=0.32)
        generator_box = RoundedRectangle(width=1.82, height=0.80, corner_radius=0.12, stroke_color="#9B6548", stroke_width=1.5, fill_color="#2C1C16", fill_opacity=1).move_to((-0.06, 0.03, 0))
        generator_label = Text("Model X", font_size=24, font=FONT, weight=BOLD, color="#F2D2BB").move_to((-0.06, 0.17, 0))
        generator_label.shift((0, -0.14, 0))  # manimble build
        continuation_arrow = Arrow((0.92, 0.03, 0), (1.42, 0.03, 0), buff=0.02, stroke_width=2.2, color="#A97454", max_tip_length_to_length_ratio=0.32)
        continuation_box = RoundedRectangle(width=4.80, height=1.36, corner_radius=0.13, stroke_color="#9B6548", stroke_width=1.5, fill_color="#2C1C16", fill_opacity=1).move_to((3.90, 0.03, 0))
        continuation_label = Text("AI-generated continuation", font_size=19, font=FONT, weight=BOLD, color="#F3A064").move_to((1.76, 0.40, 0), aligned_edge=LEFT)
        continuation_example = Text("sort donated books\nfor the spring sale.", font_size=22, line_spacing=0.36, font=FONT, color=TEXT_COLOR).move_to((1.76, -0.15, 0), aligned_edge=LEFT)
        human_training_label = Text("Human-written texts", font_size=25, font=FONT, weight=BOLD, color="#9ED3C0").move_to((-3.40, -1.60, 0))
        training_plus = MathTex(r"+", font_size=36, color=MUTED_COLOR).move_to((0, -1.60, 0))
        generated_training_label = Text("Model X continuations", font_size=25, font=FONT, weight=BOLD, color="#F3A064").move_to((3.40, -1.60, 0))
        generated_training_source = Text("After filtering", font_size=19, font=FONT, color=MUTED_COLOR).move_to((3.40, -2.03, 0))
        training_arrow = Arrow((0, -2.10, 0), (0, -2.70, 0), buff=0.03, stroke_width=2.2, color="#737C80", max_tip_length_to_length_ratio=0.28)
        training_classifier = Text("Fine-tune an encoder model", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -3.12, 0))

        training_prefix = VGroup(prefix_box, prefix_label, prefix_example)
        training_generator = VGroup(generator_box, generator_label)
        training_continuation = VGroup(continuation_box, continuation_label)
        training_samples = VGroup(human_training_label, training_plus, generated_training_label, generated_training_source)

        self.play(FadeIn(training_heading, training_prefix), run_time=0.40)
        self.play(GrowArrow(prefix_arrow), FadeIn(training_generator), run_time=0.35)
        self.play(GrowArrow(continuation_arrow), FadeIn(training_continuation), run_time=0.35)
        self.play(AddTextLetterByLetter(continuation_example), run_time=0.67)
        self.play(FadeIn(training_samples, shift=UP * 0.07), run_time=0.40)
        self.play(GrowArrow(training_arrow), FadeIn(training_classifier), run_time=0.39)
        self.wait(0.24)

        self.next_slide()
        self.remove(slide_number_2)
        slide_number_3 = Text("21", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_3)

        self.play(
            FadeOut(training_heading, training_prefix, prefix_arrow, training_generator, continuation_arrow,
                    training_continuation, continuation_example, training_samples, training_arrow, training_classifier),
            run_time=0.28,
        )
        self.play(Write(decision_rule), FadeIn(score_plot, human_key, generated_key), run_time=0.50)
        self.wait(0.24)

        self.next_slide()
        self.play(FadeIn(score_threshold), FadeIn(human_flagged, generated_flagged), run_time=0.45)
        self.wait(0.24)

        self.next_slide()
        self.play(FadeIn(roc_plot, roc_curve), FadeIn(roc_threshold), run_time=0.54)
        self.wait(0.24)

        self.next_slide()

        auc_area = VMobject(fill_color="#F3A064", fill_opacity=0.16, stroke_width=0).set_points_as_corners([*roc_points, roc_axes.c2p(1, 0), roc_axes.c2p(0, 0)]).set_z_index(-1)
        auc_label = MathTex(r"\mathrm{AUC}", r"=0.949", font_size=37, color="#F8D5B6").move_to((3.86, -3.28, 0))
        score_threshold.add_updater(update_threshold)
        self.play(threshold.animate.set_value(0.90), run_time=3.25)
        score_threshold.remove_updater(update_threshold)
        self.play(FadeIn(auc_area), Write(auc_label), run_time=0.73)
        self.wait(0.28)

        self.next_slide()

        pangram_heading = Text("Pangram 4", font_size=28, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.293, 0.848, 0), aligned_edge=LEFT)
        reported_auc = MathTex(r"\mathrm{AUROC}=", r"0.9916", font_size=48, color=TEXT_COLOR, tex_to_color_map={"0.9916": "#F8D5B6"}).move_to((-6.30, -0.184, 0), aligned_edge=LEFT)
        reported_fpr = MathTex(r"0.0041\%", font_size=44, color="#9ED3C0").move_to((-6.30, -1.27, 0), aligned_edge=LEFT)
        reported_tpr = MathTex(r"99.66\%", font_size=44, color="#F3A064").move_to((-3.14, -1.27, 0), aligned_edge=LEFT)
        reported_fpr_label = Text("Human texts flagged", font_size=21, font=FONT, color=MUTED_COLOR).move_to((-6.30, -1.77, 0), aligned_edge=LEFT)
        reported_tpr_label = Text("AI texts flagged", font_size=21, font=FONT, color=MUTED_COLOR).move_to((-3.14, -1.77, 0), aligned_edge=LEFT)
        pangram_source = Text("Glickenhaus et al. (2026) · Pangram 4 Technical Report", font_size=17, font=FONT, color="#909090").move_to((-6.30, -3.48, 0), aligned_edge=LEFT)
        pangram_stats = VGroup(pangram_heading, reported_auc, reported_fpr, reported_tpr, reported_fpr_label, reported_tpr_label, pangram_source)

        # Integral of x**exponent on [0, 1] is the reported AUROC.
        pangram_exponent = 1 / 0.9916 - 1
        pangram_fprs = (0, *(10 ** (-12 + 12 * index / 160) for index in range(161)))
        pangram_curve = VMobject(stroke_color="#FFC18F", stroke_width=3.5).set_points_as_corners([
            roc_axes.c2p(fpr, fpr ** pangram_exponent) for fpr in pangram_fprs
        ])
        # Mark the sampled point closest to the bend of the schematic power curve.
        elbow_slope = ((2 - pangram_exponent) / (1 - 2 * pangram_exponent)) ** 0.5
        elbow_fpr = (elbow_slope / pangram_exponent) ** (1 / (pangram_exponent - 1))
        pangram_elbow = min(pangram_fprs[1:], key=lambda fpr: abs(fpr - elbow_fpr))
        pangram_elbow_dot = Dot(roc_axes.c2p(pangram_elbow, pangram_elbow ** pangram_exponent), radius=0.075, color="#FFE2CB").set_z_index(2)
        pangram_swatch = Line((1.49, -2.98, 0), (2.04, -2.98, 0), color="#FFC18F", stroke_width=3.5)
        pangram_legend = Text("Pangram 4 ", font_size=20, font=FONT, color="#F8D5B6").move_to((2.20, -2.98, 0), aligned_edge=LEFT)
        comparison_key = VGroup(pangram_swatch, pangram_legend)

        self.play(
            FadeOut(decision_rule, human_key, generated_key, score_plot, score_threshold, roc_threshold,
                    human_flagged, generated_flagged, auc_area, auc_label),
            roc_curve.animate.set_stroke(color="#86959A"),
            run_time=0.40,
        )
        self.play(FadeIn(pangram_stats, shift=UP * 0.08), Create(pangram_curve), FadeIn(comparison_key), run_time=0.95)
        self.play(GrowFromCenter(pangram_elbow_dot), run_time=0.30)
        self.wait(0.28)


class part_one_editlens(Deck):
    def construct(self):
        self.next_slide()

        editing_title = Text("Detecting AI edits", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        editing_question = Text("How much did AI edit this text?", font_size=30, font=FONT, color=TEXT_COLOR).move_to((-6.30, 1.94, 0), aligned_edge=LEFT)
        draft_box = RoundedRectangle(width=12.60, height=0.78, corner_radius=0.10, stroke_color="#37584F", stroke_width=1.3, fill_color="#101B19", fill_opacity=1).move_to((0, 0.96, 0))
        draft_label = Text("Human draft", font_size=23, font=FONT, weight=BOLD, color="#9ED3C0").move_to((-6.03, 0.96, 0), aligned_edge=LEFT)
        draft_sentence = Text("We look at how stories shape us.", font_size=28, font=FONT, color=TEXT_COLOR).move_to((-3.65, 0.96, 0), aligned_edge=LEFT)
        draft_key = Dot((5.94, 0.96, 0), radius=0.075, color="#9ED3C0")
        copyedit_box = RoundedRectangle(width=12.60, height=0.78, corner_radius=0.10, stroke_color="#655546", stroke_width=1.3, fill_color="#1C1713", fill_opacity=1).move_to((0, 0.02, 0)).set_z_index(-1)
        copyedit_label = Text("Light AI edit", font_size=23, font=FONT, weight=BOLD, color="#D9B691").move_to((-6.03, 0.02, 0), aligned_edge=LEFT)
        copyedit_sentence = Text("We delve into how stories shape us.", font_size=28, font=FONT, color=TEXT_COLOR, t2c={"delve into": "#E6C29A"}, t2w={"delve into": BOLD}).move_to((-3.65, 0.02, 0), aligned_edge=LEFT)
        copyedit_key = Dot((5.94, 0.02, 0), radius=0.075, color="#D9B691")
        rewrite_box = RoundedRectangle(width=12.60, height=0.78, corner_radius=0.10, stroke_color="#805438", stroke_width=1.3, fill_color="#211610", fill_opacity=1).move_to((0, -0.92, 0))
        rewrite_label = Text("AI rewrite", font_size=23, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.03, -0.92, 0), aligned_edge=LEFT)
        rewrite_sentence = Text("Stories weave an intricate tapestry of myth, loss, and lore.", font_size=26, font=FONT, color=TEXT_COLOR, t2c={"intricate tapestry": "#FFC49A", "myth, loss, and lore": "#FFC49A"}).move_to((-3.65, -0.92, 0), aligned_edge=LEFT)
        rewrite_key = Dot((5.94, -0.92, 0), radius=0.075, color="#F3A064")

        self.add(part_one_marker(), divider)
        self.play(FadeIn(editing_title, editing_question, shift=UP * 0.08), run_time=0.32)
        self.play(FadeIn(draft_box, draft_label, draft_sentence, draft_key), run_time=0.42)
        self.play(FadeIn(copyedit_box, copyedit_label, copyedit_key), TransformFromCopy(draft_sentence, copyedit_sentence), run_time=0.57)
        self.play(FadeIn(rewrite_box, rewrite_label, rewrite_key, shift=DOWN * 0.08), AddTextLetterByLetter(rewrite_sentence, time_per_char=0.017), run_time=0.66)
        self.wait(0.24)

        self.next_slide()

        editlens_label = Text("EditLens sees only the final text", font_size=23, font=FONT, color=MUTED_COLOR, t2w={"EditLens": BOLD}, t2c={"EditLens": "#F3A064"}).move_to((-6.25, -1.94, 0), aligned_edge=LEFT)
        edit_equation = MathTex(r"\widehat{\Delta}(x)", r"= f_{\mathrm{EditLens}}(x)", r"\in[0,1]", font_size=43, color=TEXT_COLOR, tex_to_color_map={r"\widehat{\Delta}(x)": "#F3A064"}).move_to((-3.80, -2.52, 0))
        edit_scale = Line((-0.10, -2.42, 0), (6.20, -2.42, 0), stroke_width=4).set_stroke(color=["#689D8C", "#B59673", "#F3A064"]).set_sheen_direction(RIGHT)
        no_edit_dot = Dot((0.18, -2.42, 0), radius=0.095, color="#9ED3C0")
        copyedit_dot = Dot((1.57, -2.42, 0), radius=0.095, color="#D9B691")
        rewrite_dot = Dot((5.30, -2.42, 0), radius=0.095, color="#F3A064")
        less_editing = Text("Less AI editing", font_size=20, font=FONT, color="#9ED3C0").move_to((-0.10, -2.89, 0), aligned_edge=LEFT)
        more_editing = Text("More AI editing", font_size=20, font=FONT, color="#F3A064").move_to((6.20, -2.89, 0), aligned_edge=RIGHT)
        source = Text("Thai et al. · ICLR 2026", font_size=17, font=FONT, color="#909090").move_to((-6.30, -3.48, 0), aligned_edge=LEFT)

        self.play(FadeIn(editlens_label), Write(edit_equation), run_time=0.65)
        self.play(Create(edit_scale), FadeIn(less_editing, more_editing, source), run_time=0.48)
        self.play(
            LaggedStart(
                TransformFromCopy(draft_key, no_edit_dot, path_arc=-0.35),
                TransformFromCopy(copyedit_key, copyedit_dot, path_arc=-0.23),
                TransformFromCopy(rewrite_key, rewrite_dot, path_arc=-0.11),
                lag_ratio=0.26,
            ),
            run_time=0.92,
        )
        self.wait(0.28)


class part_one_cross_model_task(Deck):
    def construct(self):

        slide_number = Text("22", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        question_number = Text("RQ3", font_size=24, font=FONT, weight=BOLD, color="#F3A064").move_to((0, 0.96, 0))
        question_first_line = Text("Do generated-text detectors generalize", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.26, 0))
        question_second_line = Text("to previously unseen generators?", font_size=40, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"previously unseen generators": "#F3A064"}).move_to((0, -0.39, 0))

        self.add(question_number, question_first_line, question_second_line)
        self.wait(0.30)

        self.next_slide(notes="=== BEGIN USER NOTES ===\nWe call this task Cross-Model MGT Detection.\n=== END USER NOTES ===")  # manimble notes
        self.remove(slide_number)
        slide_number_2 = Text("23", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        title_number = Text("RQ3", font_size=20, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, 3.40, 0), aligned_edge=LEFT)
        title_first_line = Text("Do generated-text detectors generalize", font_size=32, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 2.87, 0), aligned_edge=LEFT)
        title_second_line = Text("to previously unseen generators?", font_size=32, font=FONT, weight=BOLD, color=TEXT_COLOR, t2c={"previously unseen generators": "#F3A064"}).move_to((-6.30, 2.36, 0), aligned_edge=LEFT)
        divider = Line((-6.30, 1.87, 0), (6.30, 1.87, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        task_heading = Text("Cross-Model MGT Detection", font_size=24, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 1.33, 0), aligned_edge=LEFT)
        marker = part_one_marker()

        train_heading = Text("Train", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.34, 0.35, 0))
        train_box = RoundedRectangle(width=3.92, height=1.46, corner_radius=0.12, stroke_color="#9B6548", stroke_width=1.5, fill_color="#2C1C16", fill_opacity=1).move_to((-4.34, -0.76, 0))
        train_generated = Text("LLM X outputs", font_size=22, font=FONT, weight=BOLD, color="#F3A064").move_to((-4.34, -0.52, 0))
        train_human = Text("+ human-written texts", font_size=18, font=FONT, color="#9ED3C0").move_to((-4.34, -1.02, 0))
        train_arrow = Arrow((-2.30, -0.76, 0), (-1.52, -0.76, 0), buff=0.03, stroke_width=2.2, color="#A97454")

        detector_box = RoundedRectangle(width=2.88, height=1.46, corner_radius=0.12, stroke_color="#535E63", stroke_width=1.5, fill_color="#151C20", fill_opacity=1).move_to((0, -0.76, 0))
        detector_label = Text("Detector", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, -0.52, 0))
        detector_classes = Text("Human or machine?", font_size=17, font=FONT, color=MUTED_COLOR).move_to((0, -1.02, 0))

        test_heading = Text("Test transfer", font_size=21, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((4.34, 0.35, 0))
        test_box = RoundedRectangle(width=3.92, height=1.46, corner_radius=0.12, stroke_color="#77668F", stroke_width=1.5, fill_color="#211A2B", fill_opacity=1).move_to((4.34, -0.76, 0))
        test_generated = Text("Model Y outputs", font_size=22, font=FONT, weight=BOLD, color="#CEB9EF").move_to((4.34, -0.52, 0))
        test_human = Text("+ held-out human texts", font_size=18, font=FONT, color="#9ED3C0").move_to((4.34, -1.02, 0))
        test_arrow = Arrow((2.30, -0.76, 0), (1.52, -0.76, 0), buff=0.03, stroke_width=2.2, color="#9D86BA")

        self.play(
            ReplacementTransform(question_number, title_number),
            ReplacementTransform(question_first_line, title_first_line),
            ReplacementTransform(question_second_line, title_second_line),
            FadeIn(marker, divider),
            run_time=0.72,
        )
        self.play(FadeIn(task_heading), run_time=0.32)
        self.wait(0.20)

        self.next_slide(notes="=== BEGIN USER NOTES ===\nTo evaluate the performance of our detection method, we train our detector on the output of an LLM X\n=== END USER NOTES ===")  # manimble notes
        self.play(FadeIn(train_heading, train_box, train_generated, train_human), run_time=0.38)
        self.play(GrowArrow(train_arrow), FadeIn(detector_box, detector_label, detector_classes), run_time=0.40)
        self.wait(0.20)

        self.next_slide(notes="=== BEGIN USER NOTES ===\nand we measure if we can transfer to another generative model Y.\n=== END USER NOTES ===")  # manimble notes
        self.play(FadeIn(test_heading, test_box, test_generated, test_human), GrowArrow(test_arrow), run_time=0.45)
        self.wait(0.25)


class part_one_cross_model_setup(Deck):
    def construct(self):
        self.next_slide(notes="remobe 51")  # manimble notes
        self.next_slide()
        slide_number = Text("24", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Cross-model detection · Experimental setup", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        title_rule = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        generator_label = Text("Generators", font_size=20, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, 2.08, 0), aligned_edge=LEFT)
        generator_count = Text("51 open LLMs ", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-3.25, 2.08, 0), aligned_edge=LEFT)
        base_examples = Text("Base · GPT-2 124M–1.5B, BLOOM 560M–7.1B, LLaMA-v2 7B–70B", font_size=18, font=FONT, color=MUTED_COLOR, t2w={"Base": BOLD}).move_to((-3.25, 1.62, 0), aligned_edge=LEFT)
        chat_examples = Text("Chat · Falcon-Instruct 7B–40B, Vicuna-v1.3 7B–33B", font_size=18, font=FONT, color=MUTED_COLOR, t2w={"Chat": BOLD}).move_to((-3.25, 1.28, 0), aligned_edge=LEFT)
        generator_rule = Line((-6.30, 1.01, 0), (6.30, 1.01, 0), color=MUTED_COLOR, stroke_width=1.2, stroke_opacity=0.22)

        training_label = Text("Data and training", font_size=20, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, 0.45, 0), aligned_edge=LEFT)
        classifier = Text("One DeBERTaV3-base detector per source model", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-3.25, 0.45, 0), aligned_edge=LEFT)
        training_mix = Text("800 generated continuations + 800 human-written texts", font_size=19, font=FONT, color=MUTED_COLOR, t2c={"800 generated continuations": "#F3A064", "800 human-written texts": "#9ED3C0"}).move_to((-3.25, -0.05, 0), aligned_edge=LEFT)
        prompt = Text("Each continuation starts from a 10-word OpenWebText prefix", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-3.25, -0.47, 0), aligned_edge=LEFT)
        training_rule = Line((-6.30, -0.95, 0), (6.30, -0.95, 0), color=MUTED_COLOR, stroke_width=1.2, stroke_opacity=0.22)

        evaluation_label = Text("Evaluation", font_size=20, font=FONT, weight=BOLD, color="#F3A064").move_to((-6.30, -1.50, 0), aligned_edge=LEFT)
        evaluation_pairs = Text("Test every detector against every target model", font_size=23, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-3.25, -1.50, 0), aligned_edge=LEFT)
        evaluation_mix = Text("200 target outputs + 200 human-written texts, all held out", font_size=19, font=FONT, color=MUTED_COLOR, t2c={"200 target outputs": "#CEB9EF", "200 human-written texts": "#9ED3C0"}).move_to((-3.25, -2.00, 0), aligned_edge=LEFT)
        metric = Text("ROC-AUC averaged over five seeds", font_size=19, font=FONT, color=MUTED_COLOR).move_to((-3.25, -2.42, 0), aligned_edge=LEFT)

        self.add(title, part_one_marker(), title_rule)
        self.play(FadeIn(generator_label, generator_count, base_examples, chat_examples, generator_rule), run_time=0.39)
        self.play(FadeIn(training_label, classifier, training_mix, prompt, training_rule), run_time=0.42)
        self.play(FadeIn(evaluation_label, evaluation_pairs, evaluation_mix, metric), run_time=0.42)
        self.wait(0.28)
