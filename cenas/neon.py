import cv2,numpy as np,subprocess,sys
cv2.setNumThreads(1)
W,H=1920,1080
P=np.array([[70,22,222],[104,36,250],[150,50,255],[206,60,244],[255,52,150]],np.float32)/255
CFG={1:dict(hz=.735,th=.27,cut=.012),2:dict(hz=.70,th=.36,cut=.02),3:dict(hz=.60,th=.40,cut=.012),4:dict(hz=.735),5:dict(hz=.74,th=.25,cut=.012),6:dict(hz=.62,th=.36,cut=.012),7:dict(hz=.40,th=.16,cut=.012)}
CLIP={5:'d2',6:'d3',7:'d1'}
yy=(np.arange(H,dtype=np.float32)/H)[:,None]
def pal(t):
    x=np.clip(t,0,1)*4;i=np.minimum(x.astype(int),3);f=(x-i)[...,None];return P[i]*(1-f)+P[i+1]*f
sg=lambda x:1/(1+np.exp(-np.clip(x,-40,40)))
xx=np.linspace(-1,1,W,dtype=np.float32)[None];VIG=(1-.20*(xx**2*.45+np.where(yy<.5,(yy*2-1)**2*.5,0)))[...,None]
def B(a,s):
    k=max(1,int(s/3))
    if k>1:
        t=cv2.resize(a,(W//k,H//k),interpolation=cv2.INTER_AREA);t=cv2.GaussianBlur(t,(0,0),s/k);return cv2.resize(t,(W,H))
    return cv2.GaussianBlur(a,(0,0),s)
rg=np.random.default_rng(3);g1=lambda s:cv2.GaussianBlur(rg.standard_normal((1,W)).astype(np.float32),(0,0),s)
TL=(g1(44)*.075+g1(11)*.012+g1(2.5)*.004)[0]
def grade(fr,k):
    a=fr[...,::-1].astype(np.float32)/255;L=a@np.array([.3,.59,.11],np.float32);c=CFG[k];hz=c['hz']
    t=(yy/hz)**(1.15 if k!=4 else 1.35);gr=np.repeat(pal(t),W,1).astype(np.float32)
    if k==4:
        d=np.abs(np.arange(W)/W-.513);ed=hz+.004-(.026+TL)*np.clip(d/.12,.1,1);m=sg((ed[None]-yy)/.002)
        hp=L-B(L,14);near=np.clip(B((L>.30).astype(np.float32),26)*160,0,1);keep=cv2.GaussianBlur(np.clip((hp-.018)/.03,0,1),(0,0),.8)*(1-near)
        K=(m*(1-keep))[...,None];sky=gr*(.62+.38*np.clip(yy/hz,0,1))[...,None]
        a=np.where((yy>hz-.05)[...,None],np.clip(a,1e-4,1)**.72*np.array([1.02,.95,1.12],np.float32),a).astype(np.float32);o=np.maximum(sky*K+a*(1-K)*np.array([1.,.9,1.08],np.float32),a)+B(a*(L>.35)[...,None],22)*1.3*m[...,None]+np.array([.03,.01,.062],np.float32)*(1-m)[...,None]
    else:
        th=c['th']-(.13*np.clip(1-yy/.35,0,1) if k==2 else .09*np.clip((.50-yy)/.15,0,1) if k==5 else 0);raw=(L>th-.02)&(yy<hz)
        if k==2: raw&=((a[...,2]-a[...,0]>.02)|((yy>.36)&(L>.5)))
        ex=1.
        if k==3: ex=np.where((yy>.49)&(np.abs(xx)<.45),sg((a[...,0]-a[...,2]-.05)/.012),1.);raw&=ex>.5
        if k!=1:
            s=cv2.dilate(cv2.resize(raw.astype(np.uint8),(W//4,H//4),interpolation=cv2.INTER_AREA),np.ones((3,3),np.uint8));n,lb=cv2.connectedComponents(s);ids=np.unique(lb[:4]);ids=ids[ids>0]
            if k==2:
                q=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);bl=((q[...,2]-q[...,0]>.06)&(q[...,2]-q[...,0]<.36)&(q@np.array([.3,.59,.11],np.float32)>.40)).astype(np.float32).ravel();ar=np.bincount(lb.ravel(),minlength=n);bc=np.bincount(lb.ravel(),bl,n)
                ids=np.union1d(ids,[j for j in range(1,n) if ar[j]>60 and bc[j]>.3*ar[j]])
            con=cv2.resize(cv2.dilate(np.isin(lb,ids).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(W,H))
            if k==3: con=np.maximum(con,sg((.47-yy)/.01))
        else: con=1.
        m=sg((L-th)/.03)*con*sg((hz-yy)/c['cut'])*ex
        if k==2: m=m*np.maximum(sg((a[...,2]-a[...,0]-.02)/.02),sg((yy-.40)/.04))
        m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9);M=m[...,None]
        r=np.clip(L/(B(L*m,70)/(B(m,70)+1e-3)+1e-3),.3,1.9)
        cc=gr*(r**1.35)[...,None]*1.08;w=np.clip((a[...,0]-a[...,2])*1.6,0,1)[...,None]
        cc=cc*(1-.4*w)+np.array([1.,.26,.68],np.float32)*(L**.9)[...,None]*1.05*.4*w
        if k==2:
            sat=np.clip((a.max(-1)-a.min(-1)-.10)/.12,0,1)[...,None];gd=np.clip(a,1e-4,1)**.66*np.array([.92,.80,1.10],np.float32)*(1+.25*sat);gl=gd@np.array([.3,.59,.11],np.float32);gd=gl[...,None]+(gd-gl[...,None])*1.45
        else: gd=np.clip(a,1e-4,1)**({1:.80,5:.60,6:.92,7:.50}.get(k,.88))*np.array([.98,.82,1.22],np.float32)*({1:1.06,5:1.24,6:.80,7:.95}.get(k,.98))
        mx=a.max(-1);hi=(np.clip((mx-.62)/.2,0,1)*np.clip((a[...,0]-a[...,1]-.15)/.15,0,1))[...,None];gd=gd*(1-hi)+a*hi
        o=cc*M+gd*(1-M)
    o=o+B(np.clip(o-.60,0,1),20)*.45
    return (np.clip(o*VIG,0,1)*255).astype(np.uint8)[...,::-1]
