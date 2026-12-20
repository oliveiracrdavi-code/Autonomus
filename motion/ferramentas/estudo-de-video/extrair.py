#!/usr/bin/env python3
"""Estudo de vídeo · passo 1: extrair 1 frame a cada 50 ms + áudio 16 kHz.

Uso:
  python3 -I motion/ferramentas/estudo-de-video/extrair.py VIDEO [VIDEO ...] --id-inicial V17
  (pasta-base = env ESTUDO_BASE, padrão motion/_entrada/_estudo — fora do git)

Cria, para cada vídeo, <base>/<ID>/frames/f00000.jpg… (f00000 = 0,00 s; +50 ms por frame),
<base>/<ID>/audio16k.wav e acrescenta o vídeo ao <base>/manifest.json.
Depois rode transcrever.py (opcional) e analisar.py.
"""
import json, os, subprocess, sys

def main():
    args = sys.argv[1:]
    if not args or "-h" in args:
        print(__doc__); return
    start = "V01"
    if "--id-inicial" in args:
        i = args.index("--id-inicial"); start = args[i + 1]; del args[i:i + 2]
    base = os.environ.get("ESTUDO_BASE", "motion/_entrada/_estudo")
    os.makedirs(base, exist_ok=True)
    man_path = os.path.join(base, "manifest.json")
    man = json.load(open(man_path)) if os.path.exists(man_path) else []
    n0 = int(start.lstrip("Vv"))
    for k, video in enumerate(args):
        vid = f"V{n0 + k:02d}"
        d = os.path.join(base, vid); os.makedirs(os.path.join(d, "frames"), exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", video,
                        "-vn", "-ac", "1", "-ar", "16000", os.path.join(d, "audio16k.wav")], check=False)
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", video,
                        "-map", "0:v:0", "-vf", "fps=20", "-q:v", "3", "-start_number", "0",
                        os.path.join(d, "frames", "f%05d.jpg")], check=True)
        n = len(os.listdir(os.path.join(d, "frames")))
        man = [m for m in man if m["id"] != vid] + [{"id": vid, "file": os.path.basename(video), "origem": os.path.abspath(video)}]
        print(f"{vid}: {n} frames (50 ms) · {video}")
    json.dump(sorted(man, key=lambda m: m["id"]), open(man_path, "w"), ensure_ascii=False, indent=1)
    print("manifest:", man_path)

if __name__ == "__main__":
    main()
