#!/usr/bin/env python3
"""Generate the narration for the Burger King film and emit exact timings."""
import json
import os
import subprocess
import sys
import urllib.request
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
SRC = json.loads((ROOT / "script.json").read_text())
AUD = ROOT / "audio"
MP3 = AUD / "mp3"
RATE = 44100
GAP = 0.34
API = "https://api.elevenlabs.io/v1/text-to-speech/{}"


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *args], check=True)


def synth(line):
    mp3 = MP3 / f"{line['id']}.mp3"
    wav = MP3 / f"{line['id']}.wav"
    if wav.exists():
        return
    if not mp3.exists():
        body = json.dumps({
            "text": line["text"],
            "model_id": SRC["model"],
            "voice_settings": {"stability": .42, "similarity_boost": .8,
                               "style": .18, "use_speaker_boost": True},
        }).encode()
        req = urllib.request.Request(
            API.format(SRC["voices"]["narrator"]), data=body,
            headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"],
                     "Content-Type": "application/json", "Accept": "audio/mpeg"})
        mp3.write_bytes(urllib.request.urlopen(req, timeout=180).read())
    ffmpeg("-i", str(mp3), "-ac", "1", "-ar", str(RATE), str(wav))


def load(path):
    with wave.open(str(path)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")
    return x.astype(np.float32) / 32768.0


def trim(x, floor_db=-45.0, tail=.06):
    a = np.abs(x)
    if a.max() == 0:
        return x
    thr = a.max() * 10 ** (floor_db / 20)
    idx = np.where(a > thr)[0]
    seg = x[idx[0]: idx[-1] + 1]
    return np.concatenate([seg, np.zeros(int(tail * RATE), dtype=x.dtype)])


def main():
    MP3.mkdir(parents=True, exist_ok=True)
    lines = SRC["lines"]
    for i, line in enumerate(lines, 1):
        synth(line)
        if i % 20 == 0:
            print(f"voice {i}/{len(lines)}")

    clips = [trim(load(MP3 / f"{l['id']}.wav")) for l in lines]
    gap = np.zeros(int(GAP * RATE), dtype=np.float32)
    total = sum(len(c) for c in clips) + len(gap) * (len(clips) - 1)
    voice = np.zeros(int(total) + RATE, dtype=np.float32)
    pos, timings = 0, {}
    for line, clip in zip(lines, clips):
        voice[pos:pos + len(clip)] += clip
        timings[line["id"]] = {"start": round(pos / RATE, 3),
                               "end": round((pos + len(clip)) / RATE, 3)}
        pos += len(clip) + len(gap)

    dur = round(sum(len(c) for c in clips) / RATE + GAP * (len(clips) - 1), 3)
    voice = voice[:int(dur * RATE) + 1]
    voice /= max(1e-6, np.abs(voice).max() / 0.89)
    with wave.open(str(AUD / "voice.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes((voice * 32767).astype("<i2").tobytes())
    (AUD / "timings.json").write_text(json.dumps(timings, indent=1))
    print(f"voice.wav {dur:.2f}s  lines {len(lines)}  speech {dur:.2f}")


if __name__ == "__main__":
    sys.exit(main())
