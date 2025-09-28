from __future__ import annotations

from io import BytesIO
from pathlib import Path
from typing import Optional, BinaryIO

from PIL import Image, UnidentifiedImageError


def convert_to_webp(input_path: str | Path, output_path: Optional[str | Path] = None, *, quality: int = 80) -> str:
    """
    Convert an image (any Pillow-supported format) to WebP and save to disk.
    Kept for reuse; Streamlit app uses the in-memory variant below.
    """
    src = Path(input_path)
    if not src.exists():
        raise FileNotFoundError(f"Input file not found: {src}")

    dst = Path(output_path) if output_path else src.with_suffix(".webp")
    if dst.suffix.lower() != ".webp":
        dst = dst.with_suffix(".webp")

    try:
        with Image.open(src) as image:
            if image.mode not in ("RGB", "RGBA"):
                image = image.convert("RGB")
            image.save(str(dst), format="WEBP", quality=quality, method=6)
    except UnidentifiedImageError as exc:
        raise ValueError("Unsupported or corrupted image file.") from exc

    return str(dst)


def convert_to_webp_bytes(file_obj: BinaryIO | bytes, *, quality: int = 80) -> bytes:
    """
    Convert an uploaded image file (bytes or file-like) to WebP in-memory.

    Args:
        file_obj: Bytes or a file-like object (e.g., Streamlit UploadedFile).
        quality: WebP quality (0-100), default 80.

    Returns:
        Bytes of the converted WebP image.
    """
    try:
        # Wrap file_obj into BytesIO if needed
        if isinstance(file_obj, (bytes, bytearray)):
            source = BytesIO(file_obj)
        else:
            source = BytesIO(file_obj.read())

        with Image.open(source) as image:
            if image.mode not in ("RGB", "RGBA"):
                image = image.convert("RGB")
            output = BytesIO()
            image.save(output, format="WEBP", quality=quality, method=6)
            return output.getvalue()
    except UnidentifiedImageError as exc:
        raise ValueError("Unsupported or corrupted image file.") from exc