"""Convert all JPGs/HEIC scans in this folder to individual PDFs, then merge."""

from pathlib import Path

from PIL import Image
from pillow_heif import register_heif_opener
from pypdf import PdfWriter

# Files are often named .jpg but are actually HEIC from phone cameras
register_heif_opener()

FOLDER = Path(__file__).resolve().parent
MERGED_NAME = "Geology_Scans_merged.pdf"
IMAGE_EXTS = {".jpg", ".jpeg", ".heic", ".heif"}


def main() -> None:
    images = sorted(
        p
        for p in FOLDER.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )
    if not images:
        print(f"No image files found in {FOLDER}")
        return

    pdf_paths: list[Path] = []
    print(f"Converting {len(images)} image(s) to PDF...")
    for image_path in images:
        pdf_path = image_path.with_suffix(".pdf")
        with Image.open(image_path) as img:
            if img.mode != "RGB":
                img = img.convert("RGB")
            img.save(pdf_path, "PDF", resolution=100.0)
        pdf_paths.append(pdf_path)
        print(f"  {image_path.name} -> {pdf_path.name}")

    merged_path = FOLDER / MERGED_NAME
    writer = PdfWriter()
    for pdf_path in pdf_paths:
        writer.append(str(pdf_path))
    writer.write(str(merged_path))
    writer.close()

    print(f"\nMerged {len(pdf_paths)} PDF(s) -> {merged_path.name}")
    print(f"Done. Output: {merged_path}")


if __name__ == "__main__":
    main()
