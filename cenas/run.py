import sys,os
from neon import *
k,s0,n,mul,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
v=cv2.VideoCapture(CLIP.get(k,f'c{k}')+'.mp4');v.set(1,s0)
XF=int(os.environ.get('XF',30));step=int(sys.argv[6]) if len(sys.argv)>6 else 1;raw_c=0
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','tmp_'+out],stdin=subprocess.PIPE)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
sm=lambda x:cv2.createCLAHE(2,(8,8)).apply(cv2.cvtColor(cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY))
up=lambda f:cv2.resize(f,(W,H))*2
head=[];tot=((n-1)*mul+step-1)//step;c=0
def put(f):
    global c,raw_c
    raw_c+=1
    if (raw_c-1)%step: return
    if c<XF: head.append(f)
    elif c>=tot-XF:
        a=(c-(tot-XF)+.5)/XF;a=a*a*(3-2*a);enc.stdin.write(cv2.addWeighted(f,1-a,head[c-(tot-XF)],a,0).tobytes())
    else: enc.stdin.write(f.tobytes())
    c+=1
_rd=v.read
def rd():
    ok,x=_rd()
    if ok and x.shape[1]!=W: h=x.shape[0];w=int(h*16/9);q=(x.shape[1]-w)//2;x=cv2.resize(x[:,q:q+w],(W,H),interpolation=cv2.INTER_CUBIC)
    return ok,x
_,x=rd();g=grade(x,k);p=sm(x)
for i in range(n-1):
    ok,x2=rd()
    if not ok: print('fim',i);break
    g2=grade(x2,k);p2=sm(x2);put(g)
    if mul>1:
        F=up(dis.calc(p,p2,None));Bk=up(dis.calc(p2,p,None))
        for j in range(1,mul):
            t=j/mul
            A=cv2.remap(g,gx-F[...,0]*t,gy-F[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            Z=cv2.remap(g2,gx-Bk[...,0]*(1-t),gy-Bk[...,1]*(1-t),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            put(cv2.addWeighted(A,1-t,Z,t,0))
    g,p=g2,p2
enc.stdin.close()
if enc.wait()==0: os.rename('tmp_'+out,out)
print('ok',out,c)
