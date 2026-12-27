"""Where the website's repository is. The addon's data, icons and expected answers all come from it.

It's looked for beside this one (../flight-master-forever). Set SITE to use another copy.
"""
import os, pathlib, subprocess, sys
ROOT = pathlib.Path(os.environ.get("SITE") or pathlib.Path(__file__).resolve().parent.parent.parent / "flight-master-forever").resolve()
if not (ROOT / "source" / "build.py").is_file():
    sys.exit(f"The website's repository isn't at {ROOT}.\n"
             "Clone https://github.com/flightmasterforever/flight-master-forever beside this one, or set SITE to its folder.")

def test_page():
    """Build the website's test page from its sources as they are now, so an old one is never used, and return its address."""
    subprocess.run([sys.executable, str(ROOT / "source" / "build.py"), "--test"], check=True)
    return (ROOT / "source" / "test" / "index.html").as_uri()
