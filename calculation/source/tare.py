"""Figure measurements in cropped 1.65x scans, axis skew accounted for at each reading."""
import csv,hashlib,json
h=hashlib.sha256(open('parameters.json','rb').read()).hexdigest()
# 1200 psia sting, left, roll zero. Values read independently from lines at the same x.
# y-axis zeros and tick spacings via linear interpolation of vertical tick values, rounded pixels
items=[
 ('2q',113,'normal_lbf',592,191,458,7.10),
 ('2r',114,'side_lbf',551,130,31,-7.10),
 ('2u',117,'jet_lbf',596,195,427,35.70),
 ('2s',115,'pitch_plot_units',529,237,326,18.0)]
with open('../tunnel.csv','w') as f:
 w=csv.writer(f);w.writerow(['test','figure','PDF_page','sting_psia','left_roll_deg','quantity','x','line_y','zero_y','pixels_per_unit','reading','check','hash'])
 vals=[]
 for fig,page,name,x,y,z,s in items:
  v=(z-y)/s;vals.append(v)
  w.writerow(['IA142',fig,page,1200,0,name,x,y,z,s,v,'manual, allow 3 pixels on line and zero',h])
 normal,side,jet,moment=vals
 print('normal',normal/8/jet,'side',side/8/jet,'side/normal',side/normal,'remaining orthogonal component',(1-(side**2+normal**2)/(8*jet)**2)**.5)
