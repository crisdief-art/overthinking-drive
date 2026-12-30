# foto: "2006 Range Rover Sport HST", The Car Spy, CC BY 2.0 (Wikimedia Commons)
import cv2, numpy as np, glob, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/home/claude/overthinking-drive/cenas')
from noite import tabela
d=glob.glob('/tmp/claude-tool-results/*/')[0]; K=1450/840
P=np.zeros((int(920*K),int(1600*K),3),np.uint8)
for f,x,y in (('dnlbjm',160,0),('e4lokr',920,0),('j8gdq0',160,440),('4ngouk',920,440)):
    i=cv2.imread(glob.glob(d+f'*{f}*')[0]); X,Y=round((x-160)*K),round(y*K); h,w=i.shape[:2]; h=min(h,P.shape[0]-Y); w=min(w,P.shape[1]-X); P[Y:Y+h,X:X+w]=i[:h,:w]
S=1.2; P=cv2.resize(P,(1920,int(920*S)),interpolation=cv2.INTER_AREA)   # c*1.2
H0,W0=P.shape[:2]
c=lambda *p:np.array([[x*S,y*S] for x,y in p],np.float32)
q2=lambda *p:c(*[(760+x/K,y/K) for x,y in p]); q3=lambda *p:c(*[(x/K,440+y/K) for x,y in p])
def poly(pts,b=0): m=np.zeros((H0,W0),np.uint8); cv2.fillPoly(m,[np.round(pts*8).astype(np.int32)],255,cv2.LINE_AA,3); m=m.astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),b) if b else m
# apaga emblema e letras (ficariam ao contrario)
mk=np.zeros((H0,W0),np.uint8)
e=q2((520,790))[0]; cv2.ellipse(mk,(int(e[0]),int(e[1])),(56,30),0,0,360,255,-1)
for a in (((468,248),(565,285)),): 
    r=c((760+a[0][0]/K,440+a[0][1]/K),(760+a[1][0]/K,440+a[1][1]/K)); cv2.rectangle(mk,tuple(int(v) for v in r[0]),tuple(int(v) for v in r[1]),255,-1)
r=q2((822,792),(870,822)); cv2.rectangle(mk,tuple(int(v) for v in r[0]),tuple(int(v) for v in r[1]),255,-1)
P=cv2.inpaint(P,mk,9,cv2.INPAINT_TELEA)
g=np.random.default_rng(3).normal(0,5,(H0,W0)); g=cv2.GaussianBlur(g,(0,0),1.1)*2.2; m=cv2.GaussianBlur((mk>0).astype(np.float32),(0,0),2); P=np.clip(P+(g*m)[...,None],0,255).astype(np.uint8)
# aro do volante (contorno de fora) por ajuste de elipse
rim=q2((60,335),(138,275),(250,205),(370,167),(500,153),(630,163),(750,195),(900,275),(1040,405),(1110,490),(1165,600),(1190,720)); el=cv2.fitEllipse(np.vstack([rim,q3((1165,60)),q2((-10,425))]).astype(np.float32)); print('aro',el)
aro=np.zeros((H0,W0),np.uint8); cv2.ellipse(aro,(tuple(el[0]),(el[1][0],el[1][1]),el[2]),255,-1,cv2.LINE_AA); aro=aro.astype(np.float32)/255
topo=c((-5,214),(100,212),(260,203),(350,199.5),(480,198),(600,192),(760,186),(900,186),(1200,225),(1386,253))
par=q2((1080,437),(1222,447),(1306,280),(1362,130),(1412,0))
vid=poly(np.vstack([c((-5,-5)),topo,par[1:],c((1579,-5))]))*(1-aro)
# luz
L=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
n=.27*L**1.2
sup=poly(np.vstack([topo[:8],c((900,186),(860,330),(690,320),(400,312),(-5,316))]),2)*(1-aro)
gr=np.random.default_rng(5).normal(0,1,(H0,W0)); gr=cv2.GaussianBlur(gr,(0,0),1.3)
yy=np.arange(H0)[:,None]/S; dash=.045+.045*np.exp(-((yy-203)/26)**2)+.005*gr; n=n*(1-sup)+dash*sup
arco=poly(q2((-10,660),(30,560),(120,430),(260,320),(420,262),(560,255),(720,295),(860,380),(960,480),(1040,600),(1060,700),(980,650),(900,520),(780,390),(640,315),(500,297),(350,315),(210,400),(110,520),(40,650)),2)
br=np.clip((L-.38)/.2,0,1)*arco; n=n*(1-br)+(.038+.005*gr)*br
dir_=poly(q2((1080,430),(1235,447),(1285,590),(1180,590),(1130,480)),3)*(1-aro); n=n*(1-dir_*.55)
# telas
F=lambda s,w='medium':ImageFont.truetype(subprocess.run(["fc-match","-f","%{file}",f"Inter:{w}"],capture_output=True,text=True).stdout,s)
FL=True   # a foto sera espelhada: desenhar as telas ja espelhadas
def tela(w,h,fn): i=Image.new('RGB',(w,h),(5,3,16)); fn(ImageDraw.Draw(i),i,w,h); return np.array(i.transpose(Image.FLIP_LEFT_RIGHT))[...,::-1].astype(np.float32)
def cluster(d,i,w,h):
    for y in range(h): d.line((0,y,w,y),fill=(int(8+10*y/h),int(5+6*y/h),int(28+34*y/h)))
    for cx,val,sub,fr in ((w*.24,"25","mph",.30),(w*.76,"D","",.22)):
        R=h*.52; cy=h*.60
        d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(10,7,34),outline=(96,76,190),width=3)
        d.arc((cx-R+10,cy-R+10,cx+R-10,cy+R-10),170,370,fill=(58,44,130),width=12); d.arc((cx-R+10,cy-R+10,cx+R-10,cy+R-10),170,170+200*fr*1.6,fill=(190,150,255),width=12)
        for k in range(21):
            a=np.radians(170+k*10); r1=R-28; r2=R-(38 if k%2 else 48); d.line((cx+r1*np.cos(a),cy+r1*np.sin(a),cx+r2*np.cos(a),cy+r2*np.sin(a)),fill=(150,135,225),width=2)
        d.text((cx,cy-h*.18),val,font=F(int(h*.23),'semibold'),fill=(240,234,255),anchor='mm')
    d.text((w*.5,h*.17),"late night",font=F(int(h*.085)),fill=(188,172,240),anchor='mm')
    d.polygon([(w*.465,h*.62),(w*.535,h*.62),(w*.507,h*.28),(w*.493,h*.28)],fill=(50,38,112)); d.line((w*.5,h*.6,w*.5,h*.32),fill=(196,160,255),width=3)
def central(d,i,w,h):
    d.rectangle((0,0,w,h*.56),fill=(13,9,40)); rs=np.random.default_rng(8)
    for k in range(9): y=h*(.06+.058*k); d.line((0,y,w,y+h*rs.uniform(-.04,.04)),fill=(48,38,104),width=3)
    for k in range(6): x=w*(.06+.18*k); d.line((x,0,x+w*rs.uniform(-.12,.12),h*.56),fill=(48,38,104),width=3)
    d.line([(w*.5,h*.56),(w*.5,h*.36),(w*.60,h*.22),(w*.60,0)],fill=(178,132,255),width=11,joint='curve')
    x,y=w*.5,h*.42; d.polygon([(x,y-24),(x+17,y+18),(x,y+9),(x-17,y+18)],fill=(248,242,255))
    d.rectangle((0,h*.56,w,h),fill=(9,6,28)); s=w*.24; x0,y0=w*.07,h*.61
    d.rounded_rectangle((x0,y0,x0+s,y0+s),14,fill=(70,40,140)); d.ellipse((x0+s*.3,y0+s*.18,x0+s*.72,y0+s*.60),fill=(226,196,255)); d.rectangle((x0,y0+s*.72,x0+s,y0+s*.76),fill=(150,110,230))
    d.text((w*.37,h*.635),"late night streets",font=F(int(w*.068),'semibold'),fill=(240,234,255),anchor='lm'); d.text((w*.37,h*.68),"overthinking drive",font=F(int(w*.054)),fill=(160,148,214),anchor='lm')
    d.rounded_rectangle((w*.07,h*.79,w*.93,h*.796),3,fill=(60,48,118)); d.rounded_rectangle((w*.07,h*.79,w*.36,h*.796),3,fill=(190,150,255))
    y=h*.87; r=w*.05; d.rectangle((w*.5-r*.55,y-r,w*.5-r*.15,y+r),fill=(240,234,255)); d.rectangle((w*.5+r*.15,y-r,w*.5+r*.55,y+r),fill=(240,234,255))
    for q,cx in ((1,w*.70),(-1,w*.30)): d.polygon([(cx-q*r*.7,y-r*.8),(cx+q*r*.5,y),(cx-q*r*.7,y+r*.8)],fill=(200,188,245)); d.rectangle((min(cx+q*r*.55,cx+q*r*.8),y-r*.8,max(cx+q*r*.55,cx+q*r*.8),y+r*.8),fill=(200,188,245))
def cola(t,pts): h,w=t.shape[:2]; return cv2.warpPerspective(t,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),pts.astype(np.float32)),(W0,H0),flags=cv2.INTER_AREA)
cor=tabela('violeta')[(np.clip(n**.86*1.12,0,1)*1023).astype(int)]
# cluster digital: dentro do capuz, atras do volante
hub=poly(q2((-60,668),(130,672),(150,640),(285,608),(500,598),(745,608),(890,668),(1010,690),(1010,900),(-60,900)))
mc=poly(q2((92,700),(118,560),(190,470),(330,418),(500,404),(680,418),(830,462),(912,560),(935,700)))*(1-hub)
cor=cor*(1-mc[...,None])+np.array([14,5,7],np.float32)*mc[...,None]
qc=q2((128,418),(892,418),(908,742),(112,742)); mt=poly(q2((122,690),(140,560),(205,482),(335,434),(500,421),(675,434),(815,478),(884,562),(905,690)),.6)*(1-hub); tc=cola(tela(1100,430,cluster),qc)
cor=cor*(1-mt[...,None])+tc*mt[...,None]
# moldura preta brilhante no lugar do gps, do radio e do ar
fas=poly(np.vstack([c((272,331),(551,331),(556,452)),q3((948,115),(912,583),(212,548),(262,118)),c((262,452))]),.8)
fas_l=np.array([26,9,13],np.float32)+np.array([30,12,18],np.float32)*np.exp(-((yy-350)/40)**2)[...,None]+np.array([34,13,20],np.float32)*np.clip((yy-430)/260,0,1)[...,None]
cor=cor*(1-fas[...,None])+fas_l*fas[...,None]
qt=c((278,340),(545,340),(521,752),(172,742)); mt2=poly(qt,.7); t2=cola(tela(760,1040,central),qt); cor=cor*(1-mt2[...,None])+t2*mt2[...,None]
bri=np.clip(tc*mt[...,None]+t2*mt2[...,None]-60,0,255); cor=cor+cv2.GaussianBlur(bri,(0,0),16)*.35+cv2.GaussianBlur(bri,(0,0),70)*.35
# quadro final: espelha (volante a esquerda) e baixa
DY=int(sys.argv[1]) if len(sys.argv)>1 else 276
A=np.zeros((1080,1920,3),np.float32); V=np.ones((1080,1920),np.float32)
hh=min(1080-DY,H0); A[DY:DY+hh]=cor[:hh]; V[DY:DY+hh]=vid[:hh]
i1=(1579*S); 
for y in range(DY): x=int(i1+(DY-y)*.378); u=int((DY-y)*.378); A[y,u:]=cor[3,:1920-u]; A[y,x:]=np.where(np.arange(1920)[x:,None]>=1900,cor[3,1895],A[y,x:]); V[y,max(0,min(1920,x)):]=0
A=cv2.resize(A[:,:1906],(1920,1080)); V=cv2.resize(V[:,:1906],(1920,1080)); A=A[:,::-1]; V=V[:,::-1]
np.savez_compressed('/home/claude/clips/painel06.npz',a=np.clip(A,0,255).astype(np.uint8),v=(np.clip(cv2.GaussianBlur(V.copy(),(0,0),.9),0,1)*255).astype(np.uint8))
v=cv2.VideoCapture('/home/claude/clips/s01.mp4'); v.set(1,30); x=v.read()[1]; UP=235
e=np.zeros_like(x); e[:1080-UP]=x[UP:]; Vv=cv2.GaussianBlur(V.copy(),(0,0),.9)[...,None]
cv2.imwrite('/home/claude/clips/pt06.jpg',np.clip(e*Vv+A*(1-Vv),0,255).astype(np.uint8),[1,92])
