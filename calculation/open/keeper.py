"""Only the independent keeper runs this in an isolated working directory.
Python 3.12 with PyMuPDF 1.27.2.3 and curl. Distribute only the open/ outputs.
No program in the model should read from seals/ or call this script.
"""
from pathlib import Path
import hashlib, subprocess, csv, json, os, fitz
os.umask(0o077)
Path('open').mkdir(exist_ok=True)
Path('seals').mkdir(exist_ok=True)
def digest(file):
    return hashlib.sha256(Path(file).read_bytes()).hexdigest()
sources={
 'R2': ('19950018020','44fce0b220e35e8ed2d5638bccfe9d93810293e91fb403ed2631e09d3121708e'),
 'R4': ('20020016724','cae37a3c82990558827e6415e0f8b6e8ba82aab4e4543b783bd900d0bd53bbf8'),
 'R5': ('19760006102','52a702f4d525c8db3424a07fb19bfec5f4daa66faadb833121033ce7a02882f0'),
 'R6': ('20120011570','726b082d0a92b930ce6066a63090a509dca0b4e6d5b7e1f6e0546f8c08b0d203'),
 'R15': ('19900003335','9734fda663bde0c54efb2cb4cd3b186fae0cbf0fa23f8d89e63a5b9879a688c9')
}
record={}
for k,(number,h) in sources.items():
    file=Path(f'seals/{k}.pdf')
    url=f'https://ntrs.nasa.gov/api/citations/{number}/downloads/{number}.pdf'
    if not file.exists():
        for suffix in ('','?attachment=true','?download=1'):
            tmp=file.with_suffix('.part')
            if not subprocess.run(['curl','-fsSL',url+suffix,'-o',str(tmp)]).returncode and digest(tmp)==h:
                tmp.replace(file)
                break
    if not file.exists() or digest(file)!=h:
        raise RuntimeError(f'{k} unavailable or changed. No cuts allowed.')
    record[k]=dict(url=url,sha256=h)
def release(key, selections):
    src = fitz.open('seals/'+key+'.pdf')
    out = fitz.open()
    for index,crop in selections:
        p=src[index-1]
        if crop is None:
            out.insert_pdf(src,from_page=index-1,to_page=index-1,links=False,annots=False,widgets=False)
        else:
            r = fitz.Rect(crop) & p.rect
            image = p.get_pixmap(matrix=fitz.Matrix(3,3),clip=r,alpha=False)
            q=out.new_page(width=r.width,height=r.height)
            q.insert_image(q.rect,pixmap=image)
    tmp=Path('seals')/(key+'-open.pdf')
    out.save(tmp,clean=True,garbage=4,deflate=True,no_new_id=True)
    tmp.replace(Path('open')/(key+'.pdf'))
    record[key]['pdfPagesAndClips']=selections
    record[key]['outputSha256']=digest(Path('open')/(key+'.pdf'))
release('R2',[(i,None) for i in range(29,33)]+[(i,(0,0,650,bottom)) for i,bottom in [(33,430),(34,379),(35,436)]])
release('R5',[(11,(0,422,670,860))]+[(i,None) for i in [12,13,14,15,16,25,26,27,28,29]])
release('R15',[(37,None)])
release('R4',[(i,None) for i in range(3,9)]+[(1,(60,420,566,719)),(9,(70,45,561,429))])
release('R6',[(i,None) for i in range(2,13)]+[(13,(10,30,603,127))])
# Input labels transcribed by hand from the serial columns of original R2
# PDF pages 38 and 39. Group means are from the open portion of PDF page 34.
# No individual mass or temperature inferred.
groups=[(30,76.5,[1000482,1000488,1000537,1000552,1000590,1000644,1000659,1000704,1000712]),(120,76.4,[1000483,1000493,1000530,1000577,1000605,1000643,1000666,1000695,1000727])]
with Path('open/K1-inputs.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['motor_serial','nominal_group_degF','group_mean_propellant_lb','individual_temperature_degF','individual_propellant_lb'])
 for nominal,mean,ids in groups:
  for number in ids:
   w.writerow([number,nominal,mean,'',''])
record['K1-inputs.csv']={'outputSha256':digest('open/K1-inputs.csv')}
Path('open/cuts.json').write_text(json.dumps(record,indent=2)+'\n')
