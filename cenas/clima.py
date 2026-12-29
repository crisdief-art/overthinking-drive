"""Cor neon para neve e chuva (ceu branco/cinza): o degrade multiplica a luz do quadro, entao galhos e gotas continuam nitidos."""
from neon import *
# hz=horizonte, a/b=luz onde o ceu comeca/termina de pegar cor, g=clareza do chao, s=suavidade do horizonte, chao=forca do reflexo neon na neve/pista molhada
CC={'s4':dict(hz=.565,a=.42,b=.62,g=.80,s=.012,chao=.45),'s2':dict(hz=.80,a=.45,b=.70,g=.95,s=.02,chao=.40),'s3':dict(hz=.80,a=.45,b=.70,g=.95,s=.02,chao=.40),
    'r2':dict(hz=.66,a=.40,b=.66,g=.85,s=.05,chao=.75),'r3':dict(hz=.74,a=.38,b=.62,g=.90,s=.03,chao=.70),'r4':dict(hz=.50,a=.34,b=.50,g=.80,s=.05,chao=.60)}
def clima(fr,k):
    c=CC[k];a=fr[...,::-1].astype(np.float32)/255;L=a@np.array([.3,.59,.11],np.float32);hz=c['hz']
    gr=np.repeat(pal((yy/hz)**1.25),W,1).astype(np.float32);up=sg((hz-yy)/c['s'])
    w=np.clip((L-c['a'])/(c['b']-c['a']),0,1);w=w*w*(3-2*w)
    ref=np.array([.78,.42,1.0],np.float32)
    sky=gr*np.clip(L*1.12,0,1.05)[...,None]
    q=np.clip(a,1e-4,1)**c['g'];Lq=q@np.array([.3,.59,.11],np.float32);gd=(Lq[...,None]+(q-Lq[...,None])*1.25)*np.array([.86,.74,1.10],np.float32)
    near=np.exp(-np.clip(yy-hz,0,1)/.22);p2=np.repeat(P[3][None,None]*near[...,None]+np.array([.55,.40,1.],np.float32)*(1-near[...,None]),W,1)
    r=(w*c['chao'])[...,None];gd=gd*(1-r)+p2*np.clip(Lq*1.05,0,1)[...,None]*r
    gd=gd*(1-.72*up*np.clip(w*(1-w)*4+np.clip((L-c['a']+.16)/.16,0,1)*(w<.02),0,1))[...,None]
    M=(up*w)[...,None];o=sky*M+gd*(1-M)
    red=np.clip((a[...,0]-np.maximum(a[...,1],a[...,2])-.18)/.15,0,1)[...,None] if k!='r2' else 0;o=o*(1-red)+np.clip(a*1.1,0,1)*red
    o=o+B(np.clip(o-.60,0,1),20)*.35
    return (np.clip(o*VIG,0,1)*255).astype(np.uint8)[...,::-1]
