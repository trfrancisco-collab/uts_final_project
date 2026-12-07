# Re-make the page images after you change your PDF.
# Run from the main folder:  python3 tools/convert.py "your-file.pdf"
import sys, os
import fitz  # pip install pymupdf pillow
from PIL import Image

if len(sys.argv) < 2:
    print('Usage: python3 tools/convert.py "your-file.pdf"'); sys.exit(1)

doc = fitz.open(sys.argv[1])
os.makedirs("pages", exist_ok=True)

def blank(p):
    pix = p.get_pixmap(matrix=fitz.Matrix(.3, .3), colorspace=fitz.csRGB)
    return min(pix.samples) >= 250

last = len(doc)
while last > 0 and blank(doc[last - 1]):   # drop blank pages at the end
    last -= 1

for i in range(last):
    pix = doc[i].get_pixmap(matrix=fitz.Matrix(2, 2), colorspace=fitz.csRGB)
    Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(
        f"pages/page-{i+1:02d}.webp", quality=84, method=6)
print(f"Done: {last} pages saved. Set TOTAL = {last} in index.html")
