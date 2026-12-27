"""Change only the moving fitting location on the stored 2 ms records.
Run from any directory. Uses the replay extract saved with this review.
"""
from pathlib import Path
import math, json
import gzip
db=json.loads(gzip.decompress(Path(__file__).with_name('original.json.gz').read_bytes()))
p=db['flight']
N=p['boosterNose']
F=p['forward']
L=p['boosterLength']
H=p['halfSpacing']
R=p['tankRadius']
def fitting(row,side,g,station):
    a,b,c,d,e,f,twist=(s/1e5 for s in row[:7])
    inch=.0254
    length=L*inch
    # Unit noseward vector in tank axes. x displacement is positive forwards.
    x,y,z=1+(a-d)/length, side*(b-e)/length,(c-f)/length
    m=math.hypot(x,y,z)
    x,y,z=x/m,y/m,z/m
    # R = shortest rotation from e_x to axis, times twist about e_x
    # The shortest rotation has quaternion x component zero. Its product
    # with the twist has q_x/q_w = tan(twist/2), the recorded convention.
    C,S=math.cos(twist),math.sin(twist)
    k=(y*C+z*S)
    ux,uy,uz=-k,C-y*k/(1+x),S-z*k/(1+x)
    t=(N-station)*inch
    h=-side*(H-R-g)*inch
    X=(p['shipStation']-N)*inch+a+t*x+h*ux
    Y=side*(H*inch+b)+t*y+h*uy
    Z=c+t*z+h*uz
    lo=(p['shipStation']-p['tankEnd'])*inch
    hi=(p['shipStation']-p['tankStart'])*inch
    return 1000*(math.hypot(X-min(hi,max(lo,X)),Y,Z)-R*inch)
print('parameters.json',db['hash'])
print('scaled.json',db['source'])
print('Original moving fitting',p['forwardGaps'][1],'in')
print('All distances in mm. Hits are first 2 ms samples at or below zero. No response after contact.')
print('start draw rule gap_in station_in moving_min moving_at_0.600s affected_side_first_s')
err=0.
for s,st in enumerate(db['states']):
    for ex in st['example']:
        i=ex['side']
        for j,rec in enumerate(ex['records']):
            rows=rec['path'][str(i)]
            side=(-1,1)[i]
            err=max(err,max(abs(fitting(row,side,p['forwardGaps'][1],F)-row[9]/100) for row in rows))
            for g,station in [(1.39,F),(1.88,F),(.88,F),(1.88,F-20),(1.88,F+20)]:
                ds=[fitting(row,side,g,station) for row in rows]
                hit=next((round(k*p['step'],3) for k,(row,v) in enumerate(zip(rows,ds)) if min(row[7]/100,row[8]/100,row[10]/100,v)<=0),None)
                print(s,ex['draw'],('fixed','scaled')[j],g,station,round(min(ds),2),round(ds[300],2),hit)
print('Maximum mismatch from original moving gap (mm)',err)
assert err<.03
# Critical assumed fitting location or starting gap on selected free paths.
# Use local bisection in the intervals below. A crossing need not be unique elsewhere.
def zero(fun,lo,hi):
    assert fun(lo)<0<fun(hi)
    for _ in range(30):
        mid=(lo+hi)*.5
        if fun(mid)<0:lo=mid
        else:hi=mid
    return (lo+hi)*.5
print('Selected four-loss replays. Threshold for moving fitting alone.')
print('start draw rule gap_in_at_530 station_in_at_1.88')
for s,st in enumerate(db['states']):
    for ex in st['example']:
        if ex['draw'] not in [2767,3003]:continue
        i=ex['side']
        for j,rec in enumerate(ex['records']):
            rows=rec['path'][str(i)]
            side=(-1,1)[i]
            def margin(g,t):
                return min(fitting(row,side,g,t) for row in rows)
            g=zero(lambda v:margin(v,F),.7,2)
            station=None
            if margin(1.88,460)<0:
                station=round(zero(lambda t:margin(1.88,t),460,F),1)
            print(s,ex['draw'],('fixed','scaled')[j],round(g,3),station)
print('Control. Hold the 1.88 in mount still, expand the tank by 1 in instead.')
print('start draw rule moving_min affected_side_first_s')
for s,st in enumerate(db['states']):
    for ex in st['example']:
        i=ex['side']
        for j,rec in enumerate(ex['records']):
            rows=rec['path'][str(i)]
            gaps=[fitting(row,(-1,1)[i],1.88,F)-25.4 for row in rows]
            hit=next((round(k*p['step'],3) for k,(row,v) in enumerate(zip(rows,gaps)) if min(row[7]/100-25.4,row[8]/100,row[10]/100,v)<=0),None)
            print(s,ex['draw'],('fixed','scaled')[j],round(min(gaps),2),hit)
