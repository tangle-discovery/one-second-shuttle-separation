import csv,json,numpy as np
path='source/parameters.json'
p=json.load(open(path))
# Visual centre of combined marks after rectification, in pixels, occluded parts interpolated between neighbouring knots
t=[0,.02,.03,.04,.05,.06,.07,.08,.10,.12,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.625,.65,.675,.70,.725,.75,.775,.8,.825,.85,.875,.90,.95,1,1.05,1.10,1.15,1.20,1.25,1.35,1.40,1.50,1.65,1.75,2]
data=[
([496,453,354,170,56,37,26,22,24,26,24,19,16,15,15,17,17,19,20,24,26,31,42,84,151,219,278,319,350,377,399,414,432,445,454,462,470,477,481,485,487,489,491,492,494], 
[500,460,326,143,79,79,76,72,77,76,75,72,69,69,69,70,71,72,73,75,78,82,95,131,193,256,294,333,364,388,409,425,440,455,463,471,477,482,486,490,491,492,494,495,497]),
([496,490,472,401,213,132,108,100,93,96,98,94,89,86,84,83,83,83,83,83,83,82,83,83,84,86,90,98,117,156,206,249,311,366,405,431,447,456,465,476,480,485,489,491,493],
[500,477,469,425,233,148,97,91,85,87,91,88,85,80,77,75,73,72,72,72,72,72,72,73,75,79,83,94,115,144,193,236,306,364,407,431,446,457,466,477,481,486,490,492,495])]
with open('traces.csv','w') as f:
 out=csv.writer(f);out.writerow(['case','pdf_pages','time_s','time_read_s','pressure_psia','read_psia','thrust_lbf','read_lbf','combined_pressure_mark_y','stand_mark_y'])
 for i,k in enumerate(['hot','cold']):
  P,F=data[i]; assert len(t)==len(P)==len(F)
  p[k]['trace']=[];p[k]['force']=[]
  for s,y,z in zip(t,P,F):
   pressure=round((500-y)*4);force=round((500-z)*[56,48][i])
   out.writerow([k,['32-33','34-35'][i],s,.008,pressure,30,force,300,y,z])
   p[k]['trace'].append([s,pressure]);p[k]['force'].append([s,force])
  print(k,'read integral',np.trapezoid(np.array(p[k]['force'])[:,1],t),'printed',p[k]['impulse'],'pressure',np.trapezoid(np.array(p[k]['trace'])[:,1],t))
p.update(density=.0614,exponent=.45,psia=1500,flowRT=.42,freeExtra=250,readPsi=30)
json.dump(p,open(path,'w'),indent=1)
