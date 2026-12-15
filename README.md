# Defending Against the Weaponization of Language Models: Reactive Detection and Proactive Control

PhD defense slides by **Wissam Antoun** · Sorbonne Université and Inria · 10 December 2026

## About the thesis

The presentation covers two approaches to language model safety. The first studies how to detect machine-generated text and identify which model produced it. The second examines how model backdoors work and how interventions on internal representations can suppress unwanted behavior.

## View the slides

1. Download [Part A](thesis_slides_html.zip.part-a) and [Part B](thesis_slides_html.zip.part-b) into the same folder.
2. Open a terminal in that folder and run this command to reassemble the ZIP on macOS or Linux.

   ```sh
   cat thesis_slides_html.zip.part-a thesis_slides_html.zip.part-b > thesis_slides_html.zip
   ```

   On Windows, run this command in Command Prompt.

   ```bat
   copy /b thesis_slides_html.zip.part-a+thesis_slides_html.zip.part-b thesis_slides_html.zip
   ```

3. Unzip `thesis_slides_html.zip` and open `Thesis_slides-deck-v2 HTML/Thesis_slides-deck-v2.html` in your browser. Keep the HTML file and its accompanying assets folder together so the animations play.

A [PDF version](thesis_slides.pdf) is also available.

## Slide source

The slides were built with Manimble and Manim Slides. The source files are in [`deck/`](deck/).
