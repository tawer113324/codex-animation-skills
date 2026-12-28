"""Map the stick-figure shot and sound timelines onto a new narration."""
import json
from pathlib import Path
import sys
import wave


def read(name):
    return json.loads(Path(name).read_text(encoding="utf-8-sig"))


def dump(name, data, prefix=""):
    payload = json.dumps(data, ensure_ascii=False)
    Path(name).write_text(prefix + payload + (";" if prefix else "") + "\n", encoding="utf-8")


def main():
    words = read("audio/vo.words.json")
    with wave.open("audio/vo.wav", "rb") as wav:
        duration = wav.getnframes() / wav.getframerate()
    if not words or words[-1]["s"] >= duration:
        sys.exit("Check the word timings against the recording.")
    ref = Path("audio/words_ref.json")
    if not ref.exists() or "--reset-reference" in sys.argv:
        dump(ref, words)
    old = read(ref)
    if [w["w"] for w in old] != [w["w"] for w in words]:
        sys.exit("Script changed. Use voice --reset-reference and retime web/shots.js and audio.py.")
    anchors = []
    for a, b in zip(old, words):
        if not anchors or (a["s"] > anchors[-1][0] + .001 and b["s"] > anchors[-1][1] + .001):
            anchors.append([a["s"], b["s"]])
    warp = {"anchors": anchors, "old_end": old[-1]["e"], "new_end": duration}
    dump("audio/words_new.json", words)
    dump("audio/warp.json", warp)
    dump("web/words.js", words, "const WORDS = ")
    dump("web/warp.js", warp, "window.WARP = ")
    print(f"{len(words)} words, {duration:.3f}s. Updated web/words.js and web/warp.js.")


if __name__ == "__main__":
    main()
