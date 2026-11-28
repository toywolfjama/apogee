"""Download the Mandarin syllable recordings (audio-cmn, CC BY-SA) into /tmp/langdata/cmn.
Then run build_lang.py, which packs them into assets/audio/cmn/<prefix>.mp3 files."""
import os, subprocess
from zhutil import SYL
OUT = "/tmp/langdata/cmn"; os.makedirs(OUT, exist_ok=True)
URL = "https://raw.githubusercontent.com/hugolpz/audio-cmn/master/24k-abr/syllabs/cmn-{}.mp3"
names = [s.replace("ü", "v") + str(t) for s in sorted(SYL) for t in (1, 2, 3, 4)]
todo = [n for n in names if not os.path.exists(f"{OUT}/{n}.mp3")]
subprocess.run(["xargs", "-P", "24", "-I{}", "sh", "-c", f"curl -sS -m 30 -f -o {OUT}/{{}}.mp3 {URL.format('{}')} 2>/dev/null || rm -f {OUT}/{{}}.mp3"],
               input="\n".join(todo).encode())
print(len(os.listdir(OUT)), "recordings in", OUT)
