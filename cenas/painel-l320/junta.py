import cv2,numpy as np,subprocess,sys
z=np.load(sys.argv[1]); A=z['a'].astype(np.float32); V=(z['v'].astype(np.float32)/255)[...,None]; UP=235; ini,n=int(sys.argv[3]),int(sys.argv[4])
tela=np.clip((cv2.GaussianBlur(A.max(2),(0,0),2)-150)/60,0,1)[...,None]
v=cv2.VideoCapture(sys.argv[2]); T=int(v.get(7)); luz=[]
for _ in range(T): luz.append(cv2.resize(v.read()[1][235:700],(32,18),interpolation=cv2.INTER_AREA).mean())
luz=np.array(luz); g=np.exp(-.5*(np.arange(-30,31)/11)**2); luz=np.convolve(np.r_[luz[-30:],luz,luz[:30]],g/g.sum(),'valid'); luz=np.clip(luz/luz.mean(),.65,1.5)**.8
v.set(1,ini); enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',sys.argv[5]],stdin=subprocess.PIPE)
for i in range(n):
    x=v.read()[1]; e=np.empty_like(x); e[:1080-UP]=x[UP:]; e[1080-UP:]=x[-1:]
    k=luz[(ini+i)%T]; enc.stdin.write(np.clip(e*V+A*(k+(1-k)*tela)*(1-V),0,255).astype(np.uint8).tobytes())
enc.stdin.close(); print(enc.wait(),luz.min(),luz.max())
