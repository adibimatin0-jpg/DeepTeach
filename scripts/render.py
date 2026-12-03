"""Render an HTML/SVG file to PNG with headless Chrome:  render.py in out W H [scale] [transparent]"""
import subprocess, sys, os, shutil
def render(src, out, w, h, scale=2, transparent=False):
    cmd = ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
           f"--window-size={w},{h}", f"--force-device-scale-factor={scale}", "--virtual-time-budget=4000",
           f"--screenshot={os.path.abspath(out)}"]
    if transparent: cmd.append("--default-background-color=00000000")
    cmd.append("file://" + os.path.abspath(src))
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
if __name__ == "__main__":
    a = sys.argv
    render(a[1], a[2], int(a[3]), int(a[4]), float(a[5]) if len(a) > 5 else 2, len(a) > 6)
