from airlimit import *
with (out/'nose.csv').open('w') as f0:
    wr=csv.writer(f0);wr.writerow(['rule',*fields])
    for st in [0,1]:
        d=design(st,5001)
        for m in [15,31]:
            for method in ['fixed','scaled']:
                y,g=compute(st,m,d) if method=='scaled' else sim(d,m)
                for l in range(2):
                    row=[method,*stats(st,m,l,y,g)];wr.writerow(row);print(row[:-1],flush=True)
