FROM python:3.13-alpine3.24 AS slides
WORKDIR /build
COPY thesis_slides_html.zip.part-* ./
COPY docker/prepare_slides.py ./
RUN python prepare_slides.py

FROM nginx:stable-alpine
RUN rm -rf /usr/share/nginx/html/*
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf
COPY website/ /usr/share/nginx/html/
COPY thesis_slides.pdf /usr/share/nginx/html/thesis_slides.pdf
COPY --from=slides /out/slides/ /usr/share/nginx/html/slides/
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD wget -q -O /dev/null http://127.0.0.1/ || exit 1
