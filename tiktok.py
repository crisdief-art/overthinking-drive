"""tiktok.txt: 'NN' monta a versao em pe (quase 60 min, o limite do TikTok) e guarda em Releases > tiktok. Nao publica nada: quem publica e o Zernio."""
import os, subprocess
from montar import dur, montar
nn = open("tiktok.txt").read().split()[0]; arq = f"overthinking-drive-{nn}.mp4"
loops = int(3560//dur(f"videos/{nn}/tiktok-loop.mp4")); v, n = montar(nn, loops, "bruto.mp4", "tiktok-")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "bruto.mp4", "-c", "copy", "-movflags", "+faststart", arq], check=True); os.remove("bruto.mp4")
gh = lambda *a, c=True: subprocess.run(["gh", *a], check=c)
if gh("release", "view", "tiktok", c=False).returncode: gh("release", "create", "tiktok", "--title", "Versoes para o TikTok", "--notes", "Arquivos do robo")
gh("release", "upload", "tiktok", arq, "--clobber")
print("PRONTO:", round(dur(arq)/60, 2), "min,", os.path.getsize(arq), "bytes", f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/tiktok/{arq}")
