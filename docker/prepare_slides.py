"""Join the committed ZIP parts and package the animated export for Nginx."""

from pathlib import Path, PurePosixPath
import shutil
import tempfile
import zipfile

parts = sorted(Path(".").glob("thesis_slides_html.zip.part-*"))
if not parts:
    raise SystemExit("No animated slide ZIP parts found")

output = Path("/out/slides")
output.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryFile() as joined:
    for part in parts:
        with part.open("rb") as source:
            shutil.copyfileobj(source, joined)
    joined.seek(0)
    with zipfile.ZipFile(joined) as archive:
        pages = [
            PurePosixPath(info.filename)
            for info in archive.infolist()
            if info.filename.endswith(".html")
            and not info.filename.startswith("__MACOSX/")
        ]
        if len(pages) != 1:
            raise SystemExit(f"Expected one exported slide HTML file, found {len(pages)}")
        page = pages[0]
        for info in archive.infolist():
            path = PurePosixPath(info.filename)
            if path.is_absolute() or ".." in path.parts:
                raise SystemExit(f"Unsafe ZIP entry: {info.filename}")
            if info.is_dir() or "__MACOSX" in path.parts or path.name.startswith("."):
                continue
            if not path.is_relative_to(page.parent):
                continue
            relative = path.relative_to(page.parent)
            destination = output / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(info) as source, destination.open("wb") as target:
                shutil.copyfileobj(source, target)
        (output / page.name).rename(output / "index.html")
print(f"Packaged {page.name} and its assets at /slides/")
