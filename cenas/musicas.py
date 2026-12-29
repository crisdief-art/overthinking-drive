import numpy as np,scipy.io.wavfile as w
from scipy.ndimage import uniform_filter1d as uf
S=48000
def L(i,a,b):
    s,x=w.read(f'p{i}.wav');x=x.astype(np.float32)/32768;return x[int(a*S):int(b*S)]
def J(A,d=9):
    o=A[0].copy();n=d*S;t=np.linspace(0,np.pi/2,n)[:,None].astype(np.float32);marks=[0]
    for b in A[1:]:
        marks.append((len(o)-n/2)/S);o=np.concatenate([o[:-n],o[-n:]*np.cos(t)+b[:n]*np.sin(t),b[n:]])
    return o,marks
s2,_=J([L(2,3,172),L(2,184,284)]);s4,_=J([L(4,2,176),L(4,183,226),L(4,244,287)])
x6=L(6,3,278);e=np.sqrt(uf((x6**2).mean(1),int(S*2.2))+1e-9);x6=x6*np.clip((.105/e)**.8,.5,3.6)[:,None].astype(np.float32)
ordem=[('Sleepless Highways',L(1,3,286)),('Warm Haze Cruise',s2),('Stillmind Sanctuary',L(3,3,280)),('Quiet Highway Journey',s4),('Purple Sky Highway',L(5,2,284)),('Quiet Arrival',x6)]
o,m=J([a for _,a in ordem],10)
n=10*S;t=np.linspace(0,np.pi/2,n)[:,None].astype(np.float32);o[-n:]=o[-n:]*np.cos(t)+o[:n]*np.sin(t);o=o[n:];m=[0]+[k-10 for k in m[1:]]
o=np.clip(o,-.95,.95);w.write('ciclo.wav',S,(o*32767).astype(np.int16))
for (k,_),q in zip(ordem,m): print(f'{int(q)//60}:{int(q)%60:02d} {k}')
a=o.mean(1);n=S*2;r=20*np.log10(np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1))+1e-6);d=np.diff(r)
print('dur',len(o)/S,'min',r.min().round(1),'med',np.median(r).round(1),'max',r.max().round(1),'subida',d.max().round(1),'em',d.argmax()*2)
