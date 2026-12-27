"""Read the selected IA111 scans at 144 dpi, oriented upright. One-based PDF numbering."""
from pathlib import Path
import fitz,sys
from PIL import Image
pdf=fitz.open('ref/19760014177.pdf')
def extract(i,scale=2):
 p=pdf[i-1]
 pm=p.get_pixmap(matrix=fitz.Matrix(scale,scale).prerotate(90),colorspace=fitz.csGRAY)
 return Image.frombytes('L',(pm.width,pm.height),pm.samples)
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):
  extract(i).save('ref/a%d.png'%i)
