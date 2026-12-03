# Builds index.html from src.html.  Usage: python3 build.py [SITE_URL]
import sys, pathlib
here = pathlib.Path(__file__).parent
C = "ee5e192ea1d31656d658e9d8eb368deac8e85f05"
GH = "https://github.com/z0r0z/tacit/blob/" + C + "/"
site = (sys.argv[1].rstrip("/") + "/") if len(sys.argv) > 1 else ""
s = (here / "src.html").read_text()
s = s.replace("{GH}", GH).replace("{SITE}", site).replace("{SHORT}", C[:7])
(here / "index.html").write_text(s)
