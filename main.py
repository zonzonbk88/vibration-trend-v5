import json,os,math
from statistics import median as s
U='insufficient_data'
def c(t,v):
 a=[q for q in zip(t,map(math.log,v))if q[1]>-2]
 if len(a)<15 or a[-1][0]-a[0][0]<14:return U,None
 t,l=zip(*a)
 B=s(l[:10]);E=s(l[-10:]);Y=sorted(l[10:]);Q=Y[-2];D=E-B
 m=max([-1]+[i for i,x in enumerate(l)if x<=B+.3])
 if m>10 and 2<len(l)-m<7 and t[-1]*2-t[m]-t[m+1]<14 and s(l[m-9:m+1])-B<.12 and sorted(l[10:m+1])[-2]-B<.3:return U,None
 if Q-B>=.3 and D<=.45*(Q-B) and Y[-3]>B+.2:
  z=(B+Q)/2;j=next(i for i,x in enumerate(l)if x>z)
  return'spike_recovery',(t[max(j-1,0)]+t[j])/2
 if D<.12:return'no_change',None
 z=B+min(.25,D/2);j=[0]+[k for k,x in enumerate(l[:-1])if B-.5<=x<=z]
 return('sustained_rise'if E-s(l[-20:-10])>.12 else'step_stable'),(t[j[-1]]+t[j[-1]+1])/2
e=os.environ;I=e['MAKEFUN_INPUT_DIR'];O=e['MAKEFUN_OUTPUT_DIR']
for f in os.listdir(I):
 a,z=c(*json.load(open(I+'/'+f)).values())
 json.dump({'label':a,'onset_time':z},open(O+'/'+f[:-3]+'.out','w'))
