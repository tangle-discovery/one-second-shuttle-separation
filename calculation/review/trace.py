import fitz
from PIL import Image,ImageDraw
f=fitz.open('open/R2.pdf')
for i,(x0,y0,x1,y1) in enumerate([(112,271,534,515),(111.4,85.2,522,381),(115.4,80.5,538.5,322),(124,86,534,381.5)]):
 p=f[3+i]
 top=[2,3,-1,-.6][i]
 fmax=[2000,28000,2000,24000][i]
 end=[3.5,2,3.5,2][i]
 pm=p.get_pixmap(matrix=fitz.Matrix(4,4),colorspace=fitz.csGRAY)
 img=Image.frombytes('L',[pm.width,pm.height],pm.samples)
 new=img.transform((1050,520),Image.Transform.AFFINE,((x1-x0)*4/(600*end),(x0-x1)*0+[-.004,-.008,.004,.005][i],x0*4,top*4/(600*end),(y1-y0-top)*4/500,y0*4),resample=Image.Resampling.BILINEAR).convert('RGB')
 d=ImageDraw.Draw(new,'RGBA')
 for j in range(0,1050,30):d.line((j,0,j,500),(255,0,0,70));d.text((j,500),str(round(j/600,2)),fill='red')
 for j in range(0,500,25):d.text((985,j),str(round(fmax*(1-j/500))),fill='red')
 new.save('ref/plot%d.png'%i)
