"""Cor da serie 'late night streets' (rua a noite, uma cor so): azul profundo nas sombras, violeta nos meios, lilas claro nas luzes, com halo nos postes.
Uso: noite.py ENTRADA.mp4 SAIDA.mp4 COR [INICIO DURACAO LENTO]   COR = azul | violeta | roxo; LENTO = 1.5 e o padrao (carro a uns 40 km/h).
O laco fecha sozinho com fusao de 1,5 s. Quadro de teste: noite.py ENTRADA.mp4 q.jpg COR SEGUNDO"""
import cv2, numpy as np, subprocess, sys
W, H, XF = 1920, 1080, 45
# paradas: luz -> cor RGB
CORES = {
 'azul':    [(0,(3,4,22)),(.18,(14,18,78)),(.45,(44,58,188)),(.75,(112,138,250)),(1,(226,232,255))],
 'violeta': [(0,(7,3,24)),(.18,(32,14,86)),(.45,(88,48,196)),(.75,(166,118,252)),(1,(244,226,255))],
 'roxo':    [(0,(12,3,24)),(.18,(54,14,84)),(.45,(140,46,184)),(.75,(216,120,244)),(1,(255,228,252))]}
def tabela(c):
    x = np.linspace(0, 1, 1024); p = CORES[c]
    return np.stack([np.interp(x, [a for a, _ in p], [b[k] for _, b in p]) for k in (2, 1, 0)], -1).astype(np.float32)
def cor(fr, T, ganho):
    a = fr.astype(np.float32)/255; L = np.clip(a @ np.array([.16, .52, .32], np.float32)*ganho, 0, 1)
    L = L**.72                                   # abre as sombras: rua e carros visiveis
    halo = cv2.GaussianBlur(cv2.resize(np.clip(L-.72, 0, 1), (480, 270), interpolation=cv2.INTER_AREA), (0, 0), 14)
    L = np.clip(L*.94+cv2.resize(halo, (W, H))*.75, 0, 1)
    o = T[(L*1023).astype(np.int32)]
    v = np.clip((a[..., 2]-np.maximum(a[..., 1], a[..., 0])*1.9-.12)/.2, 0, 1)[..., None]*.55   # lanternas dos carros continuam rosadas
    o = o*(1-v)+np.array([120, 50, 255], np.float32)*np.clip(a[..., 2:3]*1.2, 0, 1)*v
    return np.clip(o, 0, 255).astype(np.uint8)
def ler(v):
    ok, x = v.read()
    if not ok: return None
    h, w = x.shape[:2]; e = max(W/w, H/h)
    if (w, h) != (W, H): x = cv2.resize(x, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC); h, w = x.shape[:2]; x = x[(h-H)//2:(h-H)//2+H, (w-W)//2:(w-W)//2+W]
    return x
def ganho_de(v, ini, dur, fps):
    p = []
    for k in range(8):
        v.set(1, int((ini+dur*k/8)*fps)); x = ler(v)
        if x is not None: p.append(np.percentile(cv2.cvtColor(x[H//2:], cv2.COLOR_BGR2GRAY), 60)/255)
    return float(np.clip(.27/max(np.median(p), .02), .8, 2.4))   # o mesmo ganho no clipe todo: nao pisca
def quadros(v, ini, dur, fps, lento):
    """30 quadros por segundo na velocidade pedida; os quadros que faltam sao calculados pelo movimento (sem fantasma)."""
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); cl = cv2.createCLAHE(2, (8, 8))
    p = lambda x: cl.apply(cv2.cvtColor(cv2.resize(x, (960, 540), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)); up = lambda f: cv2.resize(f, (W, H))*2
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); R = lambda i, f, t: cv2.remap(i, gx-f[..., 0]*t, gy-f[..., 1]*t, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    v.set(1, int(ini*fps)); a, b, i, k, F = ler(v), ler(v), 0, -1, None; pa, pb = p(a), p(b)
    for n in range(int(dur*lento*30)):
        s = n/30/lento*fps; j = int(s); t = s-j
        while i < j:
            a, pa, b, i = b, pb, ler(v), i+1
            if b is None: return
            pb = p(b)
        if t < .02: yield a; continue
        if k != i: F, G, k = up(dis.calc(pa, pb, None)), up(dis.calc(pb, pa, None)), i
        yield cv2.addWeighted(R(a, F, t), 1-t, R(b, G, 1-t), t, 0)
def main():
    ent, sai, c = sys.argv[1:4]; T = tabela(c); v = cv2.VideoCapture(ent); fps = v.get(5); D = v.get(7)/fps
    ini = float(sys.argv[4]) if len(sys.argv) > 4 else 0; dur = min(float(sys.argv[5]), D-ini-.1) if len(sys.argv) > 5 else D-ini-.1; lento = float(sys.argv[6]) if len(sys.argv) > 6 else 1
    g = ganho_de(v, 0, D-.5, fps)
    if sai.endswith(".jpg"): v.set(1, int(ini*fps)); cv2.imwrite(sai, cor(ler(v), T, g), [1, 93]); return
    dec = quadros(v, ini, dur, fps, lento)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sai], stdin=subprocess.PIPE)
    cab, fila, n = [], [], 0
    while True:
        x = next(dec, None)
        if x is None: break
        q = cor(x, T, g)
        if n < XF: cab.append(q)
        else:
            fila.append(q)
            if len(fila) > XF: enc.stdin.write(fila.pop(0).tobytes())
        n += 1
    for k, q in enumerate(fila):
        a = (k+.5)/XF; a = a*a*(3-2*a); enc.stdin.write(cv2.addWeighted(q, 1-a, cab[k], a, 0).tobytes())
    enc.stdin.close(); print("ok", sai, "quadros", n-XF, "ganho", round(g, 2), "codigo", enc.wait())
if __name__ == "__main__": main()
