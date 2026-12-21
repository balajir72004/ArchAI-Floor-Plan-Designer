from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

from datetime import datetime
import io


def generate_pdf(fig, design):

    buffer = io.BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    page_width, page_height = A4

    # =====================================
    # HEADER
    # =====================================

    pdf.setFillColorRGB(0.10, 0.20, 0.45)

    pdf.rect(
        0,
        page_height - 100,
        page_width,
        100,
        fill=1
    )

    pdf.setFillColorRGB(1, 1, 1)

    pdf.setFont("Helvetica-Bold", 25)

    pdf.drawString(
        45,
        page_height - 55,
        "ArchAI"
    )

    pdf.setFont("Helvetica", 11)

    pdf.drawString(
        45,
        page_height - 75,
        "Architectural Floor Plan Report"
    )

    # =====================================
    # DESIGN INFORMATION
    # =====================================

    pdf.setFillColorRGB(0.1, 0.1, 0.1)

    pdf.setFont("Helvetica-Bold", 16)

    pdf.drawString(
        45,
        page_height - 140,
        "Design Information"
    )

    pdf.setFont("Helvetica", 11)

    details = [
        f"Design Name: {design.get('design_name', 'My Design')}",
        f"Plot Length: {design['length']} Feet",
        f"Plot Width: {design['width']} Feet",
        f"Plot Area: {design['length'] * design['width']} Sq.ft",
        f"Bedrooms: {design['bedrooms']}",
        f"Bathrooms: {design['bathrooms']}",
        f"Kitchen: {design['kitchen']}",
        f"Living Rooms: {design['living_room']}",
        f"Parking: {design['parking']}",
        f"Layout Style: {design['layout_style']}",
        f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    ]

    y = page_height - 170

    for detail in details:

        pdf.drawString(50, y, detail)

        y -= 20

    # =====================================
    # FLOOR PLAN IMAGE
    # =====================================

    image_buffer = io.BytesIO()

    fig.savefig(
        image_buffer,
        format="png",
        dpi=180,
        bbox_inches="tight"
    )

    image_buffer.seek(0)

    pdf.setFont("Helvetica-Bold", 15)

    pdf.drawString(
        45,
        420,
        "Generated Floor Plan"
    )

    pdf.drawImage(
        ImageReader(image_buffer),
        45,
        75,
        width=500,
        height=330,
        preserveAspectRatio=True,
        anchor="c",
        mask="auto"
    )

    # =====================================
    # FOOTER
    # =====================================

    pdf.setFont("Helvetica", 9)

    pdf.drawCentredString(
        page_width / 2,
        35,
        "Generated using ArchAI | Visualization Prototype"
    )

    pdf.save()

    buffer.seek(0)

    return buffer