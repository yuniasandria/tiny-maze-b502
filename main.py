from glob import*;f=glob('/input/*')[0];a=open(f).read().split()[1:];w=open('/output/'+f[7:-2]+'out','w')
while a:
 R,C=map(int,a[:2]);g='#'*C+'#'.join(a[2:R+2])+'##'*C;a=a[R+2:];d={g.index('S'):0};q=[*d]
 for p in q:
  for m in p-1,p+1,p+~C,p-~C:
   if g[m]>'#'and m not in d:d[m]=d[p]+1;q+=m,
 print(d.get(g.index('E'),-1),file=w)
