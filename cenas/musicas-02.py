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
s2,_=J([L(2,3,173),L(2,191,287)])
ordem=[('Last Glow Highway',L(1,14,285)),('Lowlight Cruise',L(4,2,286)),('Violet Dusk Horizons',L(3,3,284)),('Hollow Lights',L(5,6,174)),('Last Kin Road',L(6,5,284)),('Sleep Lace',s2)]
o,m=J([a for _,a in ordem],10)
n=10*S;t=np.linspace(0,np.pi/2,n)[:,None].astype(np.float32);o[-n:]=o[-n:]*np.cos(t)+o[:n]*np.sin(t);o=o[n:];m=[0]+[k-10 for k in m[1:]]
o=np.clip(o,-.95,.95);w.write('ciclo.wav',S,(o*32767).astype(np.int16))
for (k,_),q in zip(ordem,m): print(f'{int(q)//60}:{int(q)%60:02d} {k}')
a=o.mean(1);n=S*2;r=20*np.log10(np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1))+1e-6);d=np.diff(r)
print('dur',len(o)/S,'min',r.min().round(1),'med',np.median(r).round(1),'max',r.max().round(1),'subida',d.max().round(1),'em',d.argmax()*2)
