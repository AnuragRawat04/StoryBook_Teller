import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import portrait

def create_pdf(page_image_paths, output="data/outputs/storybook.pdf"):
    # Ensure output directory exists
    out_dir = os.path.dirname(output)
    os.makedirs(out_dir, exist_ok=True)

    c = canvas.Canvas(output, pagesize=portrait((1200, 1600)))
    for img_path in page_image_paths:
        c.drawImage(img_path, 0, 0, width=1200, height=1600)
        c.showPage()
    c.save()
    return output
