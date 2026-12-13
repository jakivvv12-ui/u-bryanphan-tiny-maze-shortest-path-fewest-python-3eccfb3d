import os;p,=os.listdir('/input');a=iter(open('/input/'+p).read().split()[1:])
for r in a:
 n=1+int(next(a));s='#'*n+'#'.join(next(a)for _ in range(int(r)));q=[s.find('E')];d={q[0]:0}
 for i in q:
  for y in i+n,i-n,i+1,i-1:
   if s[y:y+1]>'#'and y not in d:q+=y,;d[y]=d[i]+1
 print(d.get(s.find('S'),-1),file=open('/output/'+p[:-2]+'out','a'))