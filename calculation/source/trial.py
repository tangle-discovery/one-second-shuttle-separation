from fit import *
for aft in [0,1]:
 for ids in [[0,1,2,3,4,7,8],[0,1,2,3,4,5,6,7,8],[0,1,2,3,4]]:
  init=start.copy()
  if len(ids)==5:init[7:9]=[.841,.769]
  x,opt=solve(init,aft,keep=ids)
  report(x,aft)
