import os
f,=os.listdir('/input')
a=open('/input/'+f).read().split()[1:];o=[]
while a:
 R,C=map(int,a[:2]);g='#'.join(a[2:2+R]);a=a[2+R:];C+=1
 s=g.find('S');e=g.find('E');d=0;v={s};q={s}
 while q and e not in q:
  d+=1;q={j for i in q for j in(i-C,i+C,i-1,i+1)if 0<=j<len(g)and g[j]!='#'}-v;v|=q
 o+=[d if e in q else-1]
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))
