"""Draw the 1200x630 landing tile cover, in the layout of the other tiles.   python3 cover/make.py
Needs Google Chrome on a Mac and a built public/ (screenshots of its own pages fill the grid)."""
import functools, http.server, subprocess, tempfile, threading
from pathlib import Path

root = Path(__file__).resolve().parent.parent
chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(root / 'public')))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_address[1]}/'
tmp = Path(tempfile.mkdtemp())


def shot(url, out, w, h):
    subprocess.run([chrome, '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=1', '--virtual-time-budget=8000',
                    f'--window-size={w},{h}', f'--screenshot={out}', url], check=True, capture_output=True, timeout=90)


pages = ['index.html', 'find.html?year=2026&make=Toyota&model=Prius', 'search.html?from=2026&to=2026&type=EV', 'best.html',
         'electric.html', 'calculators.html', 'tips.html', 'guides.html', 'years/2026.html']
for i, p in enumerate(pages):
    shot(base + p, tmp / f'{i}.png', 1040, 1040)
imgs = ''.join(f'<img src="{(tmp / f"{i}.png").as_uri()}">' for i in range(len(pages)))
(tmp / 'cover.html').write_text(f'''<!doctype html><meta charset=utf-8><style>
body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#fff;font-family:"Helvetica Neue",Helvetica,sans-serif;color:#1a1a1a;position:relative}}
.top{{position:absolute;inset:0 0 auto 0;height:14px;background:#1a558f}}
.k{{position:absolute;left:56px;top:66px;font-size:18px;font-weight:600;letter-spacing:.06em;color:#444}}
h1{{position:absolute;left:54px;top:130px;margin:0;font-size:52px;line-height:1.15;letter-spacing:-1.5px;width:540px}}
p{{position:absolute;left:56px;top:300px;width:480px;margin:0;font-size:26px;line-height:1.4;color:#444}}p b{{color:#1a1a1a}}
.g{{position:absolute;left:596px;top:62px;display:grid;grid-template-columns:repeat(3,178px);grid-auto-rows:138px;gap:11px}}
.g img{{width:178px;height:138px;object-fit:cover;object-position:top;border:1px solid #ccc;box-sizing:border-box}}
hr{{position:absolute;left:56px;right:56px;top:554px;margin:0;border:0;border-top:3px solid #1a558f}}
.f{{position:absolute;left:56px;right:56px;top:582px;display:flex;justify-content:space-between;font-size:18px;font-weight:700}}
.f span span{{color:#1a558f}}
</style><div class=top></div><div class=k>U.S. FUEL ECONOMY · DECEMBER 2026</div><h1>FuelEconomy.gov,<br>Rebuilt</h1>
<p><b>50,744</b> cars and trucks, 1984 to 2027: gas mileage and fuel costs, kept by the Wayback Machine</p>
<div class=g>{imgs}</div><hr><div class=f><span>FUELECONOMY.GOV · <span>FROM THE WAYBACK MACHINE</span></span><span>INTERNET ARCHIVE</span></div>''')
shot((tmp / 'cover.html').as_uri(), tmp / 'cover.png', 1200, 630)
out = root / 'cover' / 'fueleconomy-cover.jpg'
subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '88', str(tmp / 'cover.png'), '--out', str(out)], check=True, capture_output=True)
srv.shutdown()
print(out)
