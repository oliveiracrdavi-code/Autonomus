#!/usr/bin/env python3
"""Estudo de vídeo · passo 2 (opcional): transcrever a fala com tempo por palavra.

Requer faster-whisper num venv próprio (o modelo é baixado de huggingface.co na 1ª vez):
  python3 -m venv .venv-stt && .venv-stt/bin/pip install faster-whisper
  .venv-stt/bin/python -I motion/ferramentas/estudo-de-video/transcrever.py [modelo] [V17 V18 ...]
Modelo padrão: large-v3-turbo (CPU, int8). Alternativas: medium, small.
Gera <base>/<ID>/transcript.json (segmentos + palavras com início/fim/probabilidade) e transcript.txt.
O áudio é lido direto do WAV com numpy (evita a incompatibilidade de versões do PyAV vista em 2026-12).
Atenção: em trechos só com música o Whisper pode "inventar" frases curtas — confira no_speech_prob.
"""
import json, os, sys, time, wave
import numpy as np
from faster_whisper import WhisperModel

base = os.environ.get("ESTUDO_BASE", "motion/_entrada/_estudo")
args = sys.argv[1:]
name = args.pop(0) if args and not args[0].upper().startswith("V") else "large-v3-turbo"
man = json.load(open(os.path.join(base, "manifest.json")))
ids = [a.upper() for a in args] or [m["id"] for m in man]
model = WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
for vid in ids:
    d = os.path.join(base, vid); t1 = time.time()
    with wave.open(os.path.join(d, "audio16k.wav"), "rb") as wf:
        audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    segs, info = model.transcribe(audio, beam_size=5, word_timestamps=True, vad_filter=False,
                                  condition_on_previous_text=False)
    out = {"id": vid, "model": name, "language": info.language,
           "language_probability": round(info.language_probability, 3), "duration": round(info.duration, 2), "segments": []}
    lines = []
    for s in segs:
        out["segments"].append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                                "avg_logprob": round(s.avg_logprob, 3), "no_speech_prob": round(s.no_speech_prob, 3),
                                "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)}
                                          for w in (s.words or [])]})
        lines.append(f"[{s.start:6.2f}–{s.end:6.2f}] {s.text.strip()}")
    json.dump(out, open(os.path.join(d, "transcript.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(d, "transcript.txt"), "w").write(
        f"# {vid} · idioma={info.language} ({info.language_probability:.2f}) · modelo={name}\n" + "\n".join(lines) + "\n")
    print(vid, info.language, len(out["segments"]), "segmentos", round(time.time() - t1, 1), "s")
