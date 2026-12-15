"""Build the simplified lifecycle from web collection to generated text."""

from common import *
from slides import article_stack


PANEL = "#142126"
BORDER = "#4E6871"
LOOP = "#F3A064"
DISCARD = "#D98680"


class intro_model_lifecycle(Deck):
    def construct(self):
        self.next_slide(notes="Data: Processing:\n• Start by scraping text from the internet like they do at CommonCrawl\n• A Filtering step is there to get rid of spam, bad, or articles\n\nTraining:\n• We train the model with next token prediction objective\n• very compute heavy and expensive\n\nGeneration:\n• Deployed in a system that allows it to answer user requests\n• Everyone is using it to automate or help with their tasks\n• Although it Lowered technical barrier to do repetitive work that was impossible or costly\n\n")  # manimble notes
        slide_number = Text("2", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("Simplified Model Lifecycle", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        opening_question = Text("How are LLMs created and used?", font_size=43, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0, 0))
        self.play(FadeIn(opening_question), run_time=0.45)
        self.wait(0.20)

        self.next_slide()

        crawl_title = Text("Crawling the Web", font_size=38, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0, 0))
        archive_label = Text("Common Crawl", font_size=26, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.55, 1.40, 0))
        first_article = article_stack(page_count=1)[0].scale(0.45).move_to((-4.55, 0.30, 0)).set_z_index(1)
        self.play(FadeOut(opening_question), run_time=0.30)
        self.play(FadeIn(title, divider), run_time=0.62)
        self.play(FadeIn(crawl_title), run_time=0.36)
        self.wait(0.42)
        self.play(crawl_title.animate.move_to((0, 2.28, 0)), run_time=0.52)
        self.play(FadeIn(archive_label, first_article), run_time=0.36)

        self.next_slide()
        belt = RoundedRectangle(width=10.14, height=0.20, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.4, fill_color=PANEL, fill_opacity=1).move_to((-0.22, -0.41, 0))
        filter_box = RoundedRectangle(width=2.48, height=1.76, corner_radius=0.16, stroke_color=ACCENT, stroke_width=2.0, fill_color="#172B23", fill_opacity=1).move_to((0, 0.32, 0)).set_z_index(2)
        filter_label = Text("Filtering", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.32, 0)).set_z_index(3)
        kept_label = Text("Training data", font_size=26, font=FONT, weight=BOLD, color=ACCENT).move_to((4.25, 1.40, 0))
        word_count = Text("Trillions of words", font_size=22, font=FONT, color=TEXT_COLOR).move_to((4.01, -0.85, 0))
        reject_tray = RoundedRectangle(width=1.36, height=0.27, corner_radius=0.07, stroke_color=DISCARD, stroke_width=1.5, fill_color=PANEL, fill_opacity=1).move_to((0, -1.97, 0)).set_z_index(2)
        rejected_label = Text("Discarded", font_size=21, font=FONT, color=DISCARD).move_to((0, -2.31, 0))
        self.play(FadeIn(belt, filter_box, filter_label, kept_label, reject_tray, rejected_label), run_time=0.45)

        # Stagger the arrivals so a new page fades in while the preceding page is inside the filter.
        intake_point = (-4.55, 0.30, 0)
        discard_path = VMobject().set_points_as_corners((intake_point, (0, 0.30, 0), (0, -1.55, 0)))
        first_keep_path = Line(intake_point, (3.61, 0.30, 0))
        kept_articles = VGroup(first_article)
        passes = [MoveAlongPath(first_article, first_keep_path, rate_func=linear, run_time=1.88)]
        for keep in (False, True, True, False, True, False, True):
            article = article_stack(page_count=1)[0].scale(0.45).move_to(intake_point).set_z_index(1)
            arrival = FadeIn(article, run_time=0.25)
            if keep:
                stack_index = len(kept_articles)
                keep_path = VMobject().set_points_as_corners((
                    intake_point, (2.90, 0.30, 0), (3.61 + 0.20 * stack_index, 0.30 + 0.06 * stack_index, 0),
                ))
                passes.append(Succession(arrival, MoveAlongPath(article, keep_path, rate_func=linear, run_time=1.88)))
                kept_articles.add(article)
            else:
                passes.append(Succession(
                    arrival,
                    MoveAlongPath(article, discard_path, rate_func=linear, run_time=1.55),
                    FadeOut(article, shift=DOWN * 0.38, run_time=0.30),
                ))

        self.play(LaggedStart(*passes, lag_ratio=0.42))
        self.play(FadeIn(word_count), run_time=0.30)
        self.wait(0.55)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("3", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        data_box = RoundedRectangle(width=3.60, height=1.60, corner_radius=0.14, stroke_color=ACCENT, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to((-4.50, 1.80, 0)).set_z_index(-1)
        data_label = Text("Data processing", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.50, 2.31, 0))
        crawl_view = VGroup(archive_label, belt, filter_box, filter_label, kept_label, reject_tray, rejected_label, kept_articles)
        self.play(
            crawl_view.animate.scale(0.24).move_to((-4.50, 1.62, 0)),
            FadeOut(crawl_title, word_count),
            FadeIn(data_box, data_label),
            run_time=0.80,
        )
        self.wait(0.15)

        train_title = Text("Predicting the next token", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.80, 2.44, 0), aligned_edge=LEFT)
        the_box = RoundedRectangle(width=1.03, height=0.84, corner_radius=0.12, stroke_color=BORDER, fill_color=PANEL, fill_opacity=1).move_to((-1.25, 0.72, 0))
        the_word = Text("The", font_size=30, font=FONT, color=TEXT_COLOR).move_to((-1.25, 0.72, 0))
        cat_box = RoundedRectangle(width=1.03, height=0.84, corner_radius=0.12, stroke_color=BORDER, fill_color=PANEL, fill_opacity=1).move_to((-0.05, 0.72, 0))
        cat_word = Text("cat", font_size=30, font=FONT, color=TEXT_COLOR).move_to((-0.05, 0.72, 0))
        sat_box = RoundedRectangle(width=1.03, height=0.84, corner_radius=0.12, stroke_color=BORDER, fill_color=PANEL, fill_opacity=1).move_to((1.15, 0.72, 0))
        sat_word = Text("sat", font_size=30, font=FONT, color=TEXT_COLOR).move_to((1.15, 0.72, 0))
        on_box = RoundedRectangle(width=1.03, height=0.84, corner_radius=0.12, stroke_color=BORDER, fill_color=PANEL, fill_opacity=1).move_to((2.35, 0.72, 0))
        on_word = Text("on", font_size=30, font=FONT, color=TEXT_COLOR).move_to((2.35, 0.72, 0))
        second_the_box = RoundedRectangle(width=1.03, height=0.84, corner_radius=0.12, stroke_color=BORDER, fill_color=PANEL, fill_opacity=1).move_to((3.55, 0.72, 0))
        second_the_word = Text("the", font_size=30, font=FONT, color=TEXT_COLOR).move_to((3.55, 0.72, 0))
        next_box = RoundedRectangle(width=1.14, height=0.84, corner_radius=0.12, stroke_color=ACCENT, stroke_width=2.3, fill_color="#172B23", fill_opacity=1).move_to((5.20, 0.72, 0))
        next_question = Text("?", font_size=32, font=FONT, weight=BOLD, color=ACCENT).move_to((5.20, 0.72, 0))
        next_word = Text("mat", font_size=30, font=FONT, weight=BOLD, color=ACCENT).move_to((5.20, 0.72, 0))
        answer_label = Text("Predicted next token", font_size=19, font=FONT, color=ACCENT).move_to((5.20, 0.04, 0))
        compute = Text("Training runs on many (up to thousands)\nof GPUs working in parallel.", font_size=25, line_spacing=0.52, font=FONT, color=MUTED_COLOR).move_to((-1.80, -1.17, 0), aligned_edge=LEFT)
        data_to_train = Arrow((-4.50, 0.96, 0), (-4.50, 0.59, 0), buff=0, stroke_width=2.4, color=BORDER)
        train_box = RoundedRectangle(width=3.60, height=1.60, corner_radius=0.14, stroke_color=ACCENT, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to((-4.50, -0.25, 0)).set_z_index(-1)
        train_label = Text("Training", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.50, 0.26, 0))

        self.play(FadeIn(train_title), run_time=0.42)
        self.play(LaggedStart(
            FadeIn(the_box, the_word, shift=UP * 0.10), FadeIn(cat_box, cat_word, shift=UP * 0.10),
            FadeIn(sat_box, sat_word, shift=UP * 0.10), FadeIn(on_box, on_word, shift=UP * 0.10),
            FadeIn(second_the_box, second_the_word, shift=UP * 0.10), FadeIn(next_box, next_question, shift=UP * 0.10),
            lag_ratio=0.23,
        ), run_time=0.95)
        self.wait(0.55)
        self.play(FadeOut(next_question), FadeIn(next_word, answer_label), run_time=0.37)
        self.play(FadeIn(compute), run_time=0.40)
        self.wait(0.80)

        self.next_slide()
        self.remove(slide_number_2)
        slide_number_3 = Text("4", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_3)

        self.play(FadeOut(answer_label), run_time=0.25)
        training_view = VGroup(
            the_box, the_word, cat_box, cat_word, sat_box, sat_word, on_box, on_word,
            second_the_box, second_the_word, next_box, next_word,
        )
        self.play(
            training_view.animate.scale(0.44).move_to((-4.50, -0.46, 0)),
            FadeOut(train_title, compute),
            GrowArrow(data_to_train),
            FadeIn(train_box, train_label),
            run_time=0.80,
        )
        self.wait(0.15)

        generation_title = Text("Ten articles from one prompt", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.80, 2.44, 0), aligned_edge=LEFT)
        prompt_box = RoundedRectangle(width=7.65, height=1.37, corner_radius=0.14, stroke_color="#416B58", stroke_width=1.4, fill_color="#172B23", fill_opacity=1).move_to((2.03, 1.45, 0))
        prompt_label = Text("USER REQUEST", font_size=17, font=FONT, weight=BOLD, color=ACCENT).move_to((-1.51, 1.87, 0), aligned_edge=LEFT)
        prompt = Text("Write ten short articles explaining\nhow solar panels work.", font_size=27, line_spacing=0.52, font=FONT, color=TEXT_COLOR).move_to((-1.51, 1.59, 0), aligned_edge=UL)
        assistant_label = Text("CHATGPT", font_size=17, font=FONT, weight=BOLD, color=ACCENT).move_to((-1.51, 0.24, 0), aligned_edge=LEFT)
        spinner = Arc(radius=0.105, angle=270 * DEGREES, color=ACCENT, stroke_width=2.8).move_to((-1.38, -0.25, 0))
        thinking = Text("Thinking…", font_size=23, font=FONT, color=MUTED_COLOR).move_to((-1.12, -0.25, 0), aligned_edge=LEFT)
        writing = Text("Writing…", font_size=23, font=FONT, color=MUTED_COLOR).move_to((-1.12, -0.25, 0), aligned_edge=LEFT)
        drafts = article_stack().scale(0.83).move_to((2.02, -1.49, 0))

        self.play(FadeIn(generation_title, prompt_box, prompt_label), run_time=0.44)
        self.play(Write(prompt), run_time=0.86)
        self.play(FadeIn(assistant_label, spinner, thinking), run_time=0.26)
        self.play(Rotate(spinner, angle=-TAU, about_point=(-1.38, -0.25, 0)), run_time=0.72, rate_func=linear)
        self.play(FadeOut(thinking), FadeIn(writing), run_time=0.18)
        self.play(Rotate(spinner, angle=-TAU, about_point=(-1.38, -0.25, 0)), run_time=0.72, rate_func=linear)
        self.play(FadeOut(spinner, writing), run_time=0.18)
        self.play(LaggedStart(*(FadeIn(page, shift=UP * 0.26) for page in drafts), lag_ratio=0.19), run_time=1.40)
        self.wait(0.55)


class intro_llm_harms(Deck):
    def construct(self):
        self.next_slide(notes="Harm at Scale:\n• Like for example flooding the web with misinformation for fake news campaign, thousands of text\n\n• All generated data will re-enter the data pipeline in the next model training\n• Intentionally influence models ")  # manimble notes
        slide_number = Text("5", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number)

        title = Text("LLM Harms", font_size=44, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-6.30, 3.60, 0), aligned_edge=UL)
        divider = Line((-6.30, 2.77, 0), (6.30, 2.77, 0), color=MUTED_COLOR, stroke_width=1.4, stroke_opacity=0.30)
        data_box = RoundedRectangle(width=3.60, height=1.60, corner_radius=0.14, stroke_color=ACCENT, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to((-4.50, 1.80, 0)).set_z_index(-1)
        data_label = Text("Data processing", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.50, 2.31, 0))
        data_to_train = Arrow((-4.50, 0.96, 0), (-4.50, 0.59, 0), buff=0, stroke_width=2.4, color=BORDER)
        train_box = RoundedRectangle(width=3.60, height=1.60, corner_radius=0.14, stroke_color=ACCENT, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to((-4.50, -0.25, 0)).set_z_index(-1)
        train_label = Text("Training", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.50, 0.26, 0))

        archive_label = Text("Common Crawl", font_size=26, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.55, 1.40, 0))
        belt = RoundedRectangle(width=10.14, height=0.20, corner_radius=0.10, stroke_color=BORDER, stroke_width=1.4, fill_color=PANEL, fill_opacity=1).move_to((-0.22, -0.41, 0))
        filter_box = RoundedRectangle(width=2.48, height=1.76, corner_radius=0.16, stroke_color=ACCENT, stroke_width=2.0, fill_color="#172B23", fill_opacity=1).move_to((0, 0.32, 0)).set_z_index(2)
        filter_label = Text("Filtering", font_size=29, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((0, 0.32, 0)).set_z_index(3)
        kept_label = Text("Training data", font_size=26, font=FONT, weight=BOLD, color=ACCENT).move_to((4.25, 1.40, 0))
        reject_tray = RoundedRectangle(width=1.36, height=0.27, corner_radius=0.07, stroke_color=DISCARD, stroke_width=1.5, fill_color=PANEL, fill_opacity=1).move_to((0, -1.97, 0)).set_z_index(2)
        rejected_label = Text("Discarded", font_size=21, font=FONT, color=DISCARD).move_to((0, -2.31, 0))
        kept_articles = VGroup(*(
            article_stack(page_count=1)[0].scale(0.45).move_to((3.61 + 0.20 * index, 0.30 + 0.06 * index, 0)).set_z_index(1)
            for index in range(5)
        ))
        crawl_view = VGroup(archive_label, belt, filter_box, filter_label, kept_label, reject_tray, rejected_label, kept_articles).scale(0.24).move_to((-4.50, 1.62, 0))
        training_view = VGroup(*(
            VGroup(
                RoundedRectangle(width=1.03, height=0.84, corner_radius=0.12, stroke_color=BORDER, fill_color=PANEL, fill_opacity=1),
                Text(word, font_size=30, font=FONT, color=TEXT_COLOR),
            ).move_to((x, 0.72, 0))
            for word, x in (("The", -1.25), ("cat", -0.05), ("sat", 1.15), ("on", 2.35), ("the", 3.55))
        ))
        training_view.add(
            RoundedRectangle(width=1.14, height=0.84, corner_radius=0.12, stroke_color=ACCENT, stroke_width=2.3, fill_color="#172B23", fill_opacity=1).move_to((5.20, 0.72, 0)),
            Text("mat", font_size=30, font=FONT, weight=BOLD, color=ACCENT).move_to((5.20, 0.72, 0)),
        )
        training_view.scale(0.44).move_to((-4.50, -0.46, 0))

        generation_title = Text("Ten articles from one prompt", font_size=34, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-1.80, 2.44, 0), aligned_edge=LEFT)
        prompt_box = RoundedRectangle(width=7.65, height=1.37, corner_radius=0.14, stroke_color="#416B58", stroke_width=1.4, fill_color="#172B23", fill_opacity=1).move_to((2.03, 1.45, 0))
        prompt_label = Text("USER REQUEST", font_size=17, font=FONT, weight=BOLD, color=ACCENT).move_to((-1.51, 1.87, 0), aligned_edge=LEFT)
        prompt = Text("Write ten short articles explaining\nhow solar panels work.", font_size=27, line_spacing=0.52, font=FONT, color=TEXT_COLOR).move_to((-1.51, 1.59, 0), aligned_edge=UL)
        assistant_label = Text("CHATGPT", font_size=17, font=FONT, weight=BOLD, color=ACCENT).move_to((-1.51, 0.24, 0), aligned_edge=LEFT)
        drafts = article_stack().scale(0.83).move_to((2.02, -1.49, 0))
        train_to_generation = Arrow((-4.50, -1.09, 0), (-4.50, -1.46, 0), buff=0, stroke_width=2.4, color=BORDER)
        generation_box = RoundedRectangle(width=3.60, height=1.60, corner_radius=0.14, stroke_color=ACCENT, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to((-4.50, -2.30, 0)).set_z_index(-1)
        generation_label = Text("Generation", font_size=25, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-4.50, -1.79, 0))

        self.add(
            title, divider, data_box, data_label, crawl_view, data_to_train,
            train_box, train_label, training_view, generation_title, prompt_box,
            prompt_label, prompt, assistant_label, drafts,
        )
        request_view = VGroup(prompt_box, prompt_label, prompt)
        self.play(
            request_view.animate.scale(0.24).move_to((-5.16, -2.53, 0)),
            assistant_label.animate.scale(0.42).move_to((-3.59, -2.03, 0)),
            drafts.animate.scale(0.28).move_to((-3.59, -2.59, 0)),
            FadeOut(generation_title),
            GrowArrow(train_to_generation),
            FadeIn(generation_box, generation_label),
            run_time=0.80,
        )
        self.wait(0.15)

        misuse_title = Text("Harm at scale", font_size=36, font=FONT, weight=BOLD, color=TEXT_COLOR).move_to((-0.68, 1.55, 0), aligned_edge=LEFT)
        misinformation_label = Text("Misinformation campaigns", font_size=27, font=FONT, weight=BOLD, color=LOOP).move_to((-0.68, 0.55, 0), aligned_edge=LEFT)
        misinformation_text = Text("Flood the web with misleading articles.", font_size=25, font=FONT, color=TEXT_COLOR).move_to((-0.68, -0.02, 0), aligned_edge=LEFT)
        grooming_label = Text("LLM grooming", font_size=27, font=FONT, weight=BOLD, color=LOOP).move_to((-0.68, -1.02, 0), aligned_edge=LEFT)
        grooming_text = Text("Shape chatbot answers via web retrieval.", font_size=25, font=FONT, color=TEXT_COLOR).move_to((-0.68, -1.59, 0), aligned_edge=LEFT)
        self.play(FadeIn(misuse_title), run_time=0.36)
        self.play(FadeIn(misinformation_label, misinformation_text), run_time=0.40)
        self.play(FadeIn(grooming_label, grooming_text), run_time=0.40)
        self.wait(0.35)

        self.next_slide()
        self.remove(slide_number)
        slide_number_2 = Text("6", font=FONT, font_size=19, color="#BBBBBB").move_to((6.76, -3.72, 0)).set_z_index(10)
        self.add(slide_number_2)

        feedback_line = VMobject(stroke_color=LOOP, stroke_width=3).set_points_as_corners((
            (-2.67, -2.30, 0), (-1.30, -2.30, 0), (-1.30, 1.59, 0), (-2.08, 1.59, 0),
        ))
        feedback_tip = Arrow((-2.08, 1.59, 0), (-2.70, 1.59, 0), buff=0, stroke_width=3, color=LOOP)
        feedback_page = article_stack(page_count=1)[0].scale(0.15).move_to((-2.67, -2.30, 0)).set_z_index(2)
        poisoning_title = Text("Model poisoning", font_size=36, font=FONT, weight=BOLD, color=LOOP).move_to((-0.68, 1.55, 0), aligned_edge=LEFT)
        feedback_text = Text(
            "Harmful text can re-enter the training\npipeline and influence future models.",
            font_size=27, line_spacing=0.62, font=FONT, color=TEXT_COLOR,
        ).move_to((-0.68, 0.32, 0), aligned_edge=LEFT)
        poisoning_text = Text(
            "Deliberately altering training data to\nchange model behavior is data poisoning.",
            font_size=25, line_spacing=0.62, font=FONT, color=MUTED_COLOR,
        ).move_to((-0.68, -1.16, 0), aligned_edge=LEFT)
        response_question = Text("So what can we do?", font_size=31, font=FONT, weight=BOLD, color=ACCENT).move_to((2.72, -3.20, 0))

        self.play(TransformFromCopy(drafts[-1], feedback_page), run_time=0.55)
        self.play(Create(feedback_line), run_time=0.70)
        self.play(
            GrowArrow(feedback_tip),
            FadeOut(misuse_title, misinformation_label, misinformation_text, grooming_label, grooming_text),
            run_time=0.35,
        )
        self.play(MoveAlongPath(feedback_page, feedback_line), FadeIn(poisoning_title, feedback_text), run_time=0.92)
        self.play(FadeOut(feedback_page, shift=LEFT * 0.46), run_time=0.24)
        self.play(FadeIn(poisoning_text), run_time=0.40)
        self.wait(0.30)

        self.next_slide()
        response_question.shift((-0.034, 0.61, 0))  # manimble build
        self.play(FadeIn(response_question), run_time=0.40)
        self.wait(0.20)
