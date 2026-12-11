import os
from bisect import*
a=os.getenv
i=a('MAKEFUN_INPUT_DIR','/input')
n=os.listdir(i)[0]
d=[*map(int,open(i+'/'+n).read().split())]
j=1;w=[]
for _ in range(d[0]):
 b=[]
 for x in d[j+1:j+1+d[j]]:b[(k:=bisect_left(b,x)):k+1]=[x]
 j+=d[j]+1;w+=[str(len(b))]
open(a('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write('\n'.join(w))
