"""Render selected PDF pages in the same orientation used for the hand readings."""
from pathlib import Path
import sys
import fitz

here = Path(__file__).resolve().parent
output = here / 'work'
output.mkdir(exist_ok=True)
with fitz.open(here.parent / 'ref/19780072070.pdf') as source:
    for page in map(int, sys.argv[1:]):
        if not 1 <= page <= len(source):
            raise ValueError(page)
        pixels = source[page - 1].get_pixmap(matrix=fitz.Matrix(1.5, 1.5), colorspace=fitz.csGRAY)
        pixels.save(output / f'{page}.png')
