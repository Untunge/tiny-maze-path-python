from glob import*
f=glob('/input/*')[0]
L=open(f).read().split('\n')
o=[];i=1
while i<len(L)-1:
 R,C=map(int,L[i].split());i+=1
 g='#'+'#'.join(L[i:i+R])+'#'*-~C;i+=R
 s=g.find('S');e=g.find('E');d={s};v={s};n=0
 while d and e not in d:
  n+=1;d={y for x in d for y in(x-1,x+1,x-C-1,x+C+1)if g[y]!='#'and y not in v}
  v|=d
 o.append(str(n if e in d else-1))
open(f.replace('input','output')[:-2]+'out','w').write('\n'.join(o))
