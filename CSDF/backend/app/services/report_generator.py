from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.utils import ImageReader

from ..core.config import settings

def generate_report(
    file_id: str,
    source_path: Path,
    metadata: Dict,
    spectrogram_path: Path,
    tamper_info: Tuple[Path, List[int]],
) -> Path:
    out_name = f"{file_id}_report.pdf"
    out_path = settings.REPORTS_DIR / out_name

    c = canvas.Canvas(str(out_path), pagesize=letter)
    width, height = letter

    # Title
    c.setFont("Helvetica-Bold", 20)
    c.drawString(1 * inch, height - 1 * inch, "Audio Forensics Report")

    # Basic info
    c.setFont("Helvetica", 12)
    c.drawString(1 * inch, height - 1.4 * inch, f"File ID: {file_id}")
    c.drawString(1 * inch, height - 1.7 * inch, f"Song/File Name: {source_path.name}")

    # Metadata block
    y = height - 2.2 * inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1 * inch, y, "Metadata")
    y -= 0.2 * inch
    c.setFont("Helvetica", 11)
    
    for k, v in metadata.items():
        line = f"- {k}: {v}"
        c.drawString(1.1 * inch, y, line[:110])
        y -= 0.18 * inch
        if y < 1.5 * inch:
            c.showPage()
            y = height - 1 * inch

    # Spectrogram
    c.setFont("Helvetica-Bold", 14)
    if y < 3.5 * inch:
        c.showPage()
        y = height - 1 * inch
    c.drawString(1 * inch, y, "Spectrogram")
    y -= 0.2 * inch
    try:
        spec_img = ImageReader(str(spectrogram_path))
        img_w, img_h = spec_img.getSize()
        max_w, max_h = 6.5 * inch, 3 * inch
        scale = min(max_w / img_w, max_h / img_h)
        draw_w, draw_h = img_w * scale, img_h * scale
        c.drawImage(spec_img, 1 * inch, y - draw_h, width=draw_w, height=draw_h)
        y -= draw_h + 0.3 * inch
    except Exception:
        c.setFont("Helvetica", 11)
        c.drawString(1.1 * inch, y, "(Could not embed spectrogram image)")
        y -= 0.3 * inch

    # Tamper Detection
    c.setFont("Helvetica-Bold", 14)
    if y < 3.5 * inch:
        c.showPage()
        y = height - 1 * inch
    c.drawString(1 * inch, y, "Tamper Detection")
    y -= 0.2 * inch
    tamper_path, suspicious = tamper_info
    try:
        tamp_img = ImageReader(str(tamper_path))
        img_w, img_h = tamp_img.getSize()
        max_w, max_h = 6.5 * inch, 3 * inch
        scale = min(max_w / img_w, max_h / img_h)
        draw_w, draw_h = img_w * scale, img_h * scale
        c.drawImage(tamp_img, 1 * inch, y - draw_h, width=draw_w, height=draw_h)
        y -= draw_h + 0.2 * inch
    except Exception:
        c.setFont("Helvetica", 11)
        c.drawString(1.1 * inch, y, "(Could not embed tamper image)")
        y -= 0.3 * inch

    # Suspicious points paragraph with auto-wrapping
    styles = getSampleStyleSheet()
    normal_style = styles["Normal"]
    
    # Create the paragraph text
    # suspicious_text = f"Suspicious points: {suspicious[:20]}{'...' if len(suspicious) > 20 else ''}"
    suspicious_text = f"Suspicious points: {suspicious}"
    
    # Create a paragraph object
    paragraph = Paragraph(suspicious_text, normal_style)
    
    # Set the width of the paragraph to fit within the margins (leaving some space on the sides)
    max_width = width - 2 * inch
    
    # Draw the paragraph on the canvas
    paragraph_width, paragraph_height = paragraph.wrap(max_width, 1000)
    paragraph.drawOn(c, 1.1 * inch, y - paragraph_height)  # Draw the paragraph at the correct position

    # Update the y position after drawing the paragraph
    y -= paragraph_height + 0.3 * inch

    # Save the PDF
    c.showPage()
    c.save()

    return out_path