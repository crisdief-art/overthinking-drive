"""3 Shorts por semana (terca, quinta e sabado, 20:00), tirados dos videos longos que ja estao no ar. shorts.txt: desligado | teste (so monta) | ligado."""
import datetime as dt, glob, json, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from montar import dur
HORA, T, BRT = 20, 22, dt.timezone(dt.timedelta(hours=-3)); INICIO = dt.date(2027, 1, 3)
# (frase na tela, titulo)
GANCHOS = [
 ("it's 2am and your brain won't shut up", "it's 2am and your brain won't shut up"),
 ("you replayed that conversation again, didn't you?", "you replayed that conversation again, didn't you?"),
 ("nothing to fix tonight. just drive.", "nothing to fix tonight. just drive"),
 ("for the ones who think too much at night", "for the ones who think too much at night"),
 ("you don't have to figure it all out tonight", "you don't have to figure it all out tonight"),
 ("breathe in. let this one pass.", "breathe in. let this one pass"),
 ("if you're still awake, this is for you", "if you're still awake, this is for you"),
 ("tomorrow can wait. stay on this road.", "tomorrow can wait. stay on this road"),
 ("send this to someone who can't sleep", "send this to someone who can't sleep"),
 ("where would you drive to right now?", "where would you drive to right now?"),
 ("some thoughts get quieter on the road", "some thoughts get quieter on the road"),
]
def quadro(texto, sub, saida):
    def f(s): x = ImageFont.truetype("Lora-Variable.ttf", s); x.set_variation_by_axes([600]); return x
    t = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(t); L = textwrap.wrap(texto, 19); y = 640-len(L)*50
    for l in L: d.text((540, y), l, font=f(84), fill=(255, 255, 255, 255), anchor="mm"); y += 104
    d.text((540, y+14), sub, font=f(40), fill=(255, 205, 245, 255), anchor="mm")
    s = Image.new("RGBA", t.size, (0, 0, 0, 0)); g = t.getchannel("A").filter(ImageFilter.GaussianBlur(20)).point(lambda v: min(255, int(v*1.7)))
    s.paste((40, 0, 90, 255), (0, 0), g); s.alpha_composite(t); s.save(saida)

def gerar(nn, n, saida="short.mp4"):
    v = json.load(open(f"videos/{nn}/video.json")); g = GANCHOS[n % len(GANCHOS)]; loop = f"videos/{nn}/tiktok-loop.mp4"; D = dur(loop); M = dur(f"videos/{nn}/musica.opus")
    ini = (n*17) % max(1, int(D-T)); mus = 40+(n*397) % int(M-T-60)
    quadro(g[0], "overthinking drive", "q1.png"); quadro("3 hours of this", "full drive on this channel", "q2.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ini), "-t", str(T), "-i", loop, "-loop", "1", "-t", str(T), "-i", "q1.png", "-loop", "1", "-t", str(T), "-i", "q2.png", "-ss", str(mus), "-t", str(T), "-i", f"videos/{nn}/musica.opus",
        "-filter_complex", f"[1]format=rgba,fade=out:st=14:d=0.8:alpha=1[a];[2]format=rgba,fade=in:st=15.2:d=0.8:alpha=1[b];[0][a]overlay[x];[x][b]overlay,format=yuv420p[v];[3:a]volume=4dB,alimiter=limit=0.8:level=0,afade=in:d=0.8,afade=out:st={T-1.5}:d=1.5[s]",
        "-map", "[v]", "-map", "[s]", "-t", str(T), "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida], check=True)
    return v, g

def main():
    modo = open("shorts.txt").read().strip()
    if modo == "desligado": print("Shorts desligados."); return
    if modo not in ("ligado", "teste"): raise SystemExit("Modo desconhecido: "+modo)
    agora = dt.datetime.now(BRT); hoje = agora.date(); sem, ds = divmod(max(0, (hoje-INICIO).days), 7); n = sem*3+{2: 0, 4: 1, 6: 2}.get(ds, 0)
    prontos = [p.split("/")[1] for p in sorted(glob.glob("videos/*/video.json")) if json.load(open(p)).get("id") and os.path.exists(p.replace("video.json", "tiktok-loop.mp4"))]
    if modo == "teste": print("Teste, nada publicado:", gerar(prontos[-1], n)[1]); return
    from publicar import entrar
    yt, canal = entrar()
    if os.environ.get("EVENTO") == "push": print("Shorts ligados: terca, quinta e sabado as 20:00, a partir de", INICIO); return
    if hoje < INICIO: print("Os Shorts comecam em", INICIO); return
    no_ar = {i["id"] for i in yt.videos().list(part="status", id=",".join(json.load(open(f"videos/{x}/video.json"))["id"] for x in ([y for y in prontos if y[0] != "s"][-25:]+[y for y in prontos if y[0] == "s"][-25:]))).execute()["items"] if i["status"]["privacyStatus"] == "public"} if prontos else set()
    prontos = [x for x in prontos if json.load(open(f"videos/{x}/video.json"))["id"] in no_ar]
    if not prontos: print("Nenhum video longo no ar ainda. Nada a publicar."); return
    dia = [x for x in prontos if x[0] != "s"]; rua = [x for x in prontos if x[0] == "s"]   # sNN = serie late night streets
    nn = [(dia or rua)[-1], (rua or dia)[-1], prontos[(n//3) % len(prontos)]][n % 3]   # terca: domingo; quinta: rua a noite; sabado: acervo
    v, g = gerar(nn, n); quando = agora.replace(hour=HORA, minute=0, second=0, microsecond=0); st = {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if quando > agora+dt.timedelta(minutes=10): st.update(privacyStatus="private", publishAt=quando.isoformat())
    from googleapiclient.http import MediaFileUpload as M
    r = yt.videos().insert(part="snippet,status", body={"snippet": {"title": g[1]+" #shorts", "description": f"the full 3 hour drive is here: https://youtu.be/{v['id']}\n\n{'empty streets' if nn[0] == 's' else 'slow roads, neon skies'} and soft music for the nights when your head won't stop talking.\n\n#sleepmusic #ambientmusic #shorts",
        "tags": ["sleep music", "ambient music", "night drive", "stop overthinking", "neon sky", "overthinking drive"], "categoryId": "10", "defaultLanguage": "en"}, "status": st}, media_body=M("short.mp4", mimetype="video/mp4", resumable=True)).execute(num_retries=5)
    print("SHORT:", r["id"], g[1], st.get("publishAt", "no ar"))

if __name__ == "__main__": main()
