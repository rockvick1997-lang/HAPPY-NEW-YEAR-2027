#!/usr/bin/env python3
"""Join everything in src/ into the single file index.html. Run: python3 build.py"""
import base64, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
URL = "https://rockvick1997-lang.github.io/HAPPY-NEW-YEAR-2027/"
FONTS = [("Rozha One", 400, "rozha-one"), ("Mukta", 400, "mukta-400"), ("Mukta", 600, "mukta-600"), ("Great Vibes", 400, "great-vibes")]
VOICE = ["greet", "hello", "dob", "time", "moon", "sky", "wish", "read", "again", "past", "remember"]

def text(name): return (SRC / name).read_text(encoding="utf-8")
def b64(name): return base64.b64encode((SRC / name).read_bytes()).decode()

fonts = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(f'fonts/{f}.woff2')}) format('woff2')}}\n" for n, w, f in FONTS)
sky = "/* Planet positions: Astronomy Engine 2.1.19, (c) Don Cross, MIT License */\n" + text("sky.min.js").replace("</script", "<\\/script")
app = text("app.js").replace("%%VOICE%%", json.dumps({n: b64(f"voice/{n}.mp3") for n in VOICE}))
page = text("page.html")
for mark, part in (("FONTS", fonts), ("SKY", sky), ("DATA", text("data.js")), ("APP", app), ("URL", URL)):
    page = page.replace(f"%%{mark}%%", part)
(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"index.html written, {len(page) // 1024} KB")
