"""Generate personalized certificates from template and participant data."""

import io
from typing import Optional, Tuple

import fitz  # PyMuPDF
from PIL import Image


def _load_font_for_image(
    font_size: int,
    font_family: str = "system-helvetica",
    font_bytes: Optional[bytes] = None,
):
    """Return a PIL ImageFont based on custom bytes or a system font."""
    from PIL import ImageFont

    # Try custom font first
    if font_bytes:
        try:
            return ImageFont.truetype(io.BytesIO(font_bytes), font_size)
        except OSError:
            pass

    # Fallback to system fonts by family
    candidates = []
    if font_family == "system-times":
        candidates = [
            "/System/Library/Fonts/Times.ttc",
            "/System/Library/Fonts/Times New Roman.ttf",
        ]
    elif font_family == "system-courier":
        candidates = [
            "/System/Library/Fonts/Courier.ttc",
        ]
    else:
        # default to Helvetica-like
        candidates = [
            "/System/Library/Fonts/Helvetica.ttc",
        ]

    for path in candidates:
        try:
            return ImageFont.truetype(path, font_size)
        except OSError:
            continue

    # Last resort
    return ImageFont.load_default()


def _overlay_text_image(
    img: Image.Image,
    text: str,
    x: float,
    y: float,
    font_size: int = 48,
    font_family: str = "system-helvetica",
    bold: bool = False,
    italic: bool = False,  # currently informational; real italic requires separate font
    underline: bool = False,
    font_bytes: Optional[bytes] = None,
) -> Image.Image:
    """Overlay styled text on PIL Image. Returns new image."""
    from PIL import ImageDraw

    img = img.copy()
    draw = ImageDraw.Draw(img)

    font = _load_font_for_image(font_size, font_family, font_bytes)

    # Simulate bold by drawing text multiple times with slight offset
    offsets = [(0, 0)]
    if bold:
        offsets.append((1, 0))

    for dx, dy in offsets:
        draw.text((x + dx, y + dy), text, font=font, fill="black")

    if underline:
        try:
            bbox = draw.textbbox((x, y), text, font=font)
            _, top, right, bottom = bbox[0], bbox[1], bbox[2], bbox[3]
            underline_y = bottom + max(1, font_size // 15)
            draw.line((x, underline_y, right, underline_y), fill="black", width=max(1, font_size // 20))
        except Exception:
            # If textbbox not available, skip underline
            pass

    return img


def _template_to_image(template_bytes: bytes, dpi: int = 150) -> Image.Image:
    """Convert first page of PDF or image bytes to a PIL Image."""
    fmt = template_bytes[:4]
    if fmt == b"%PDF":
        doc = fitz.open(stream=template_bytes, filetype="pdf")
        page = doc[0]
        pix = page.get_pixmap(dpi=dpi)
        doc.close()
        return Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    return Image.open(io.BytesIO(template_bytes)).convert("RGB")


def generate_certificate_pdf(
    template_bytes: bytes,
    placeholders: dict[str, str],
    name_x: float,
    name_y: float,
    font_size: int = 48,
    font_family: str = "system-helvetica",
    bold: bool = False,
    italic: bool = False,
    underline: bool = False,
    extra_positions: Optional[dict[str, Tuple[float, float]]] = None,
    custom_font_bytes: Optional[bytes] = None,
) -> bytes:
    """
    Generate a single certificate PDF.
    placeholders: e.g. {"{{NAME}}": "John Doe", "{{EVENT}}": "Workshop 2024"}
    extra_positions: optional {(x, y) for each placeholder key beyond {{NAME}}
    """
    extra = extra_positions or {}

    img = _template_to_image(template_bytes)

    name = placeholders.get("{{NAME}}", "")
    if name:
        img = _overlay_text_image(
            img,
            name,
            name_x,
            name_y,
            font_size=font_size,
            font_family=font_family,
            bold=bold,
            italic=italic,
            underline=underline,
            font_bytes=custom_font_bytes,
        )

    for key, (ex, ey) in extra.items():
        val = placeholders.get(key, "")
        if val:
            img = _overlay_text_image(
                img,
                val,
                ex,
                ey,
                font_size=font_size,
                font_family=font_family,
                bold=bold,
                italic=italic,
                underline=underline,
                font_bytes=custom_font_bytes,
            )

    buf = io.BytesIO()
    img.save(buf, "PDF")
    return buf.getvalue()


def get_template_size(template_bytes: bytes) -> tuple[float, float]:
    """Return (width, height) of template in points (for PDF) or pixels (for image)."""
    fmt = template_bytes[:4]
    if fmt == b"%PDF":
        doc = fitz.open(stream=template_bytes, filetype="pdf")
        rect = doc[0].rect
        doc.close()
        return rect.width, rect.height
    img = Image.open(io.BytesIO(template_bytes))
    return float(img.width), float(img.height)
