"""Build the playable pages from src/game.html.

  python3 build.py            -> index.html (site, loads assets/sprites.png)
  python3 build.py --inline   -> dist/tomoshibi.html (single file, sprites embedded; for Claude artifacts)
"""
import base64, os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "src", "game.html"), encoding="utf-8").read()
if "--inline" in sys.argv:
    b64 = base64.b64encode(open(os.path.join(here, "assets", "sprites.png"), "rb").read()).decode()
    out = src.replace("'data:image/png;base64,__SHEET__'", f"'data:image/png;base64,{b64}'")
    os.makedirs(os.path.join(here, "dist"), exist_ok=True)
    path = os.path.join(here, "dist", "tomoshibi.html")
else:
    page = src.replace("'data:image/png;base64,__SHEET__'", "'assets/sprites.png'")
    cut = page.index("</style>") + len("</style>")
    head, body = page[:cut], page[cut:]
    out = ("<!doctype html>\n<html lang=\"ja\">\n<head>\n<meta charset=\"utf-8\">\n"
           "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
           "<meta name=\"description\" content=\"AI4人のドット絵キャラで、夜空から降る灯を集めるスマホ向けミニゲーム。\">\n"
           "<style>html{box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}</style>\n"
           + head + "\n</head>\n<body>" + body + "\n</body>\n</html>\n")
    path = os.path.join(here, "index.html")
open(path, "w", encoding="utf-8").write(out)
print("wrote", os.path.relpath(path, here))
