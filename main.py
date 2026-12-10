from bisect import*
import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
g=map(int,open(I+'/'+f).read().split())
r=[]
for _ in range(next(g)):
 b=[]
 for _ in range(next(g)):
  j=bisect_left(b,x:=next(g));b[j:j+1]=x,
 r+=[str(len(b))]
open(O+'/'+f[:-2]+'out','w').write('\n'.join(r))