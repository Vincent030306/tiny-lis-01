import os
from bisect import*
n=os.listdir('/input')[0]
d=[*map(int,open('/input/'+n).read().split())]
i=1;o=[]
for _ in range(d[0]):
 b=[]
 for x in d[i+1:i+1+d[i]]:b[(j:=bisect_left(b,x)):j+1]=[x]
 i+=d[i]+1;o+=[str(len(b))]
open('/output/'+n[:-2]+'out','w').write('\n'.join(o))
