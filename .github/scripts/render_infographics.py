from pathlib import Path
from io import BytesIO
import re
import cairosvg
from PIL import Image

ROOT = Path(".")
SOURCE_DIR = ROOT / "source-infographics"
OUTPUT_DIR = ROOT / "images"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sources = sorted(SOURCE_DIR.glob("*.svg"))
if not sources:
    raise SystemExit("No SVG sources found in source-infographics/")

for source in sources:
    stem = source.stem
    if not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}-(zh|en)", stem):
        print(f"Skip unexpected SVG name: {source}")
        continue

    png_bytes = cairosvg.svg2png(
        url=str(source),
        output_width=1080,
        output_height=1920,
    )
    with Image.open(BytesIO(png_bytes)) as rendered:
        if rendered.size != (1080, 1920):
            raise ValueError(f"{source}: unexpected render size {rendered.size}")
        final_image = rendered.convert("RGB")

    output = OUTPUT_DIR / f"{stem}.jpg"
    final_image.save(
        output,
        format="JPEG",
        quality=90,
        optimize=True,
        progressive=True,
        subsampling=0,
    )

    with Image.open(output) as check:
        check.verify()
    with Image.open(output) as check:
        if check.size != (1080, 1920) or check.format != "JPEG":
            raise ValueError(f"{output}: invalid final JPEG")
    if output.stat().st_size <= 0 or output.stat().st_size > 12 * 1024 * 1024:
        raise ValueError(f"{output}: invalid file size {output.stat().st_size}")

    print(f"Created {output} ({output.stat().st_size} bytes)")
