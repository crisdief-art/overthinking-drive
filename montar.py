"""Monta videos/NN: repete loop.mp4 (sem recodificar) e o ciclo de musicas (musica.opus, que ja fecha em si mesmo)."""
import json, subprocess, sys

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], check=True, capture_output=True, text=True).stdout)

def montar(nn, loops=None, saida="video.mp4", pre=""):
    v = json.load(open(f"videos/{nn}/video.json")); d = dur(f"videos/{nn}/{pre}loop.mp4"); loops = loops or v["loops"]; total = d*loops
    open("lista.txt", "w").write(f"file 'videos/{nn}/{pre}loop.mp4'\n"*loops)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-stream_loop", "-1", "-i", f"videos/{nn}/musica.opus",
        "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}", "-c:v", "copy", "-af", f"afade=in:d=4,afade=out:st={total-12:.3f}:d=12", "-c:a", "aac", "-b:a", "192k", saida], check=True)
    f = dur(saida)
    if abs(f-total) > 2: raise SystemExit(f"Duracao errada: {f:.1f} s, esperado {total:.1f} s")
    return v, len(v["faixas"])

if __name__ == "__main__": print(montar(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)[1], "musicas |", dur("video.mp4"), "s")
