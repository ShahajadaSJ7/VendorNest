from io import BytesIO
from pathlib import Path

from django.utils import timezone
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from .models import Tender, WorkOrder

FONT = "HindSiliguri"
_REGISTERED = False


def _font() -> str:
    global _REGISTERED
    if not _REGISTERED:
        path = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "HindSiliguri-Regular.ttf"
        pdfmetrics.registerFont(TTFont(FONT, str(path)))
        _REGISTERED = True
    return FONT


def comparison_pdf(tender: Tender) -> bytes:
    font = _font()
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    _header(pdf, font, "Comparative statement")
    y = height - 38 * mm
    pdf.setFont(font, 11)
    pdf.drawString(20 * mm, y, f"{tender.code}  ·  {tender.title}")
    y -= 6 * mm
    if tender.title_bn:
        pdf.drawString(20 * mm, y, tender.title_bn)
        y -= 6 * mm
    opened = timezone.localtime(tender.opened_at).strftime("%d %b %Y, %H:%M") if tender.opened_at else "—"
    pdf.setFont(font, 9)
    pdf.drawString(20 * mm, y, f"Buyer: {tender.buyer.business_name}")
    y -= 5 * mm
    pdf.drawString(20 * mm, y, f"Opened: {opened} BST   ·   {tender.district}   ·   {tender.quantity} {tender.unit}")
    y -= 8 * mm
    pdf.setFillColorRGB(0.0, 0.345, 0.69)
    pdf.rect(20 * mm, y, width - 40 * mm, 0.4, fill=1, stroke=0)
    pdf.setFillColorRGB(0, 0, 0)
    y -= 8 * mm
    pdf.setFont(font, 9)
    headers = ["Rank", "Vendor", "Badge", "Amount (BDT)", "Days", "Channel"]
    xs = [20, 38, 95, 125, 160, 178]
    for index, label in enumerate(headers):
        pdf.drawString(xs[index] * mm, y, label)
    y -= 3 * mm
    pdf.setStrokeColorRGB(0.82, 0.82, 0.84)
    pdf.line(20 * mm, y, width - 20 * mm, y)
    y -= 6 * mm
    for rank, bid in enumerate(tender.bids.select_related("vendor"), start=1):
        badge = "Trade licence" if bid.vendor.badge_trade == "verified" else "Phone"
        waiver = " · waiver" if bid.waiver_applied else ""
        values = [
            str(rank),
            bid.vendor.business_name[:28] + waiver,
            badge,
            f"{bid.amount_bdt:,}",
            str(bid.lead_days),
            bid.channel,
        ]
        for index, value in enumerate(values):
            pdf.drawString(xs[index] * mm, y, value)
        y -= 7 * mm
        if y < 30 * mm:
            pdf.showPage()
            y = height - 20 * mm
            pdf.setFont(font, 9)
    y -= 4 * mm
    pdf.setFont(font, 8)
    pdf.setFillColorRGB(0.29, 0.29, 0.31)
    pdf.drawString(20 * mm, y, "Amounts were hidden until the deadline. Rank 1 is the lowest price, not an automatic winner.")
    y -= 4 * mm
    pdf.drawString(20 * mm, y, "VendorNest · sealed-bid sourcing for Bangladeshi SMEs")
    pdf.save()
    return buffer.getvalue()


def work_order_pdf(order: WorkOrder) -> bytes:
    font = _font()
    tender = order.tender
    bid = order.bid
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    _header(pdf, font, "Work order")
    y = height - 38 * mm
    pdf.setFont(font, 11)
    pdf.drawString(20 * mm, y, order.reference)
    y -= 8 * mm
    lines = [
        f"Buyer: {tender.buyer.business_name}",
        f"Vendor: {bid.vendor.business_name}",
        f"Tender: {tender.code} — {tender.title}",
        tender.title_bn,
        f"Quantity: {tender.quantity} {tender.unit}",
        f"Place: {tender.district}",
        f"Amount: BDT {bid.amount_bdt:,}",
        f"Lead time: {bid.lead_days} days",
        f"Awarded: {timezone.localtime(order.awarded_at).strftime('%d %b %Y, %H:%M')} BST",
    ]
    pdf.setFont(font, 10)
    for line in lines:
        if not line:
            continue
        pdf.drawString(20 * mm, y, line)
        y -= 6 * mm
    y -= 4 * mm
    pdf.setFillColorRGB(0.0, 0.345, 0.69)
    pdf.rect(20 * mm, y, width - 40 * mm, 0.4, fill=1, stroke=0)
    pdf.setFillColorRGB(0.29, 0.29, 0.31)
    y -= 8 * mm
    pdf.setFont(font, 9)
    note = (
        "This work order records the award made after sealed bids were opened on VendorNest. "
        "It is not a payment receipt and it does not move money."
    )
    for chunk in _wrap(note, 90):
        pdf.drawString(20 * mm, y, chunk)
        y -= 5 * mm
    pdf.save()
    return buffer.getvalue()


def _header(pdf, font, title: str) -> None:
    width, height = A4
    pdf.setFillColorRGB(0.0, 0.345, 0.69)
    pdf.rect(0, height - 16 * mm, width, 16 * mm, fill=1, stroke=0)
    pdf.setFillColorRGB(1, 1, 1)
    pdf.setFont(font, 12)
    pdf.drawString(20 * mm, height - 10 * mm, f"VendorNest  ·  {title}")


def _wrap(text: str, size: int) -> list[str]:
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if len(trial) > size:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines
