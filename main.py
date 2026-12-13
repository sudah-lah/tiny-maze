import os
f=os.listdir('/input')[0]
d=open('/input/'+f).read().split()
o=[];i=1
for _ in range(int(d[0])):
 r,c=int(d[i]),int(d[i+1]);i+=2
 w=c+1
 g='#'*w+'#'.join(d[i:i+r])+'#'*w;i+=r
 v=s={g.find('S')};a=-1;n=0
 while s:
  if g.find('E')in s:a=n;break
  s={q for p in s for q in(p-1,p+1,p-w,p+w)if g[q]!='#'}-v
  v|=s;n+=1
 o+=str(a),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
