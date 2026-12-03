"""Print the two sources with a local Chromium executable."""
import os, shutil, subprocess, tempfile
from pathlib import Path
p=Path(__file__).resolve().parent
chrome=os.getenv("CHROME") or shutil.which("chromium") or shutil.which("google-chrome") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for src,out in [("manuscript","MathMorph-Scaling"),("supplement","Supplement")]:
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([chrome,"--headless","--disable-gpu","--no-sandbox","--disable-extensions",
                        "--user-data-dir="+profile,"--no-pdf-header-footer","--print-to-pdf="+str(p/(out+".pdf")),
                        (p/(src+".html")).as_uri()],check=True)
