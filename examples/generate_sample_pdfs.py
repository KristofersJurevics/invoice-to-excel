"""Generate realistic sample GST invoice PDFs in examples/ using reportlab."""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def create_sample_pdf(
    path: Path,
    vendor: str,
    gstin: str,
    invoice_no: str,
    date: str,
    items: list[tuple[str, int, float, float]],
    tax: float,
    total: float,
) -> None:
    c = canvas.Canvas(str(path), pagesize=A4)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 790, "TAX INVOICE")

    c.setFont("Helvetica", 11)
    y = 760
    for line in [
        f"Vendor: {vendor}",
        f"GSTIN: {gstin}",
        f"Invoice No: {invoice_no}",
        f"Invoice Date: {date}",
        "--------------------------------------------------------------------",
        "Description | Qty | Unit Price | Amount",
    ]:
        c.drawString(50, y, line)
        y -= 18

    for desc, qty, price, amt in items:
        c.drawString(50, y, f"{desc} | {qty} | {price:.2f} | {amt:.2f}")
        y -= 18

    y -= 10
    for line in [
        "--------------------------------------------------------------------",
        f"Total GST (18%): INR {tax:.2f}",
        f"Grand Total: INR {total:.2f}",
    ]:
        c.drawString(50, y, line)
        y -= 18

    c.save()


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    create_sample_pdf(
        out_dir / "sample_invoice_1.pdf",
        vendor="Karnataka Cloud Supplies Pvt Ltd",
        gstin="29ABCDE1234F1Z5",
        invoice_no="INV-2026-001",
        date="2026-11-15",
        items=[
            ("Thermal Paper Rolls", 10, 120.0, 1200.0),
            ("Barcode Scanner USB", 1, 2800.0, 2800.0),
        ],
        tax=720.0,
        total=4720.0,
    )
    create_sample_pdf(
        out_dir / "sample_invoice_2.pdf",
        vendor="Belagavi Office Mart",
        gstin="29XYZAB5678K1Z2",
        invoice_no="BOM/26/089",
        date="2026-11-28",
        items=[
            ("A4 Copier Paper Box", 4, 250.0, 1000.0),
        ],
        tax=180.0,
        total=1180.0,
    )
    print(f"Generated sample PDFs in {out_dir}")


if __name__ == "__main__":
    main()
