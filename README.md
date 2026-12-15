# Defending Against the Weaponization of Language Models: Reactive Detection and Proactive Control

PhD defense slides by **Wissam Antoun** · Sorbonne Université and Inria · 10 December 2026

## About the thesis

The presentation covers two approaches to language model safety. The first studies how to detect machine-generated text and identify which model produced it. The second examines how model backdoors work and how interventions on internal representations can suppress unwanted behavior.

## Website

Visit **[phd.wiss.dev](https://phd.wiss.dev)** for the animated slides, the PDF,
and the embedded [defense recording](https://youtu.be/x84j0w5ejq8).
The landing page follows PDF page 38: black, white, warm orange for reactive
detection, and mint green for proactive control.

### Run with Docker

```sh
docker build -t thesis-slides:local .
docker run -d --name thesis-slides --restart unless-stopped \
  -p 127.0.0.1:29991:80 -p '[::1]:29991:80' thesis-slides:local
```

Open http://localhost:29991. Nginx configuration lives in `docker/nginx.conf`;
the landing page lives in `website/`. The build joins the committed
`thesis_slides_html.zip.part-*` files in alphabetical order and extracts the
animated export in a build stage. The final image contains only Nginx and the
public website files; no slide or configuration volumes are needed.

- `/`: landing page and embedded recording
- `/slides/`: animated presentation
- `/thesis_slides.pdf`: PDF slides

After editing the landing page or replacing the PDF/ZIP parts, rebuild the image
and recreate the container. For the home-server Compose deployment:

```sh
cd /home/wissam/repos/home-server
docker compose up -d --no-deps --build phd-slides
```

## View the slides offline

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
