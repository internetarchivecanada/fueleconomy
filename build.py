#!/usr/bin/env python3
"""Build public/ from data/.   python3 build.py   (standard library only)"""
import csv, html, io, json, re, shutil, statistics, zipfile
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

root = Path(__file__).resolve().parent
pub = root / 'public'
TITLE = 'FuelEconomy.gov, Rebuilt'
DESC = ('Look up and compare the gas mileage of cars and trucks from model years 1984 to 2027, from the Wayback Machine’s '
        'copy of FuelEconomy.gov.')
BASE = 'https://wayback-labs.sf.archive.org/fueleconomy/'
DATA_STAMP = '20261129155802'   # Wayback capture of vehicles.csv.zip
SITE_STAMP = '20261209092752'   # Wayback capture of the home page
SITE = 'https://www.fueleconomy.gov/'


def h(s):
    return html.escape(str(s if s is not None else ''), quote=True)


def wb(path, stamp=SITE_STAMP):
    return f'https://web.archive.org/web/{stamp}/{SITE}{path}'


def num(v, kind=int):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return 0
    return int(round(x)) if kind is int else round(x, 1)


# ---------- data ----------
with zipfile.ZipFile(root / 'data' / 'vehicles.csv.zip') as z:
    rows = list(csv.DictReader(io.TextIOWrapper(z.open('vehicles.csv'), 'utf-8-sig')))

CLASS_FIX = {'Standard Pickup Trucks/2wd': 'Standard Pickup Trucks 2WD', 'Vans Passenger': 'Vans, Passenger Type',
             'Special Purpose Vehicles/2wd': 'Special Purpose Vehicle 2WD', 'Special Purpose Vehicles/4wd': 'Special Purpose Vehicle 4WD',
             'Midsizel Station Wagons': 'Midsize Station Wagons'}
COLS = ['id', 'make', 'model', 'trany', 'cyl', 'disp', 'drive', 'vclass', 'fuel', 'atv', 'city', 'hwy', 'comb', 'combA',
        'cost', 'co2', 'fe', 'ghg', 'range', 'kwh', 'charge', 'motor', 'turbo']
years = defaultdict(list)
prices = defaultdict(list)
avg5 = []
for r in rows:
    fuel = r['fuelType']
    comb, cost = num(r['comb08']), num(r['fuelCost08'])
    key = ('Hydrogen' if 'Hydrogen' in fuel else 'Electricity' if fuel == 'Electricity' else 'CNG' if fuel == 'CNG'
           else 'Diesel' if fuel == 'Diesel' else 'Premium' if 'Premium' in fuel and 'E85' not in fuel
           else 'Midgrade' if fuel == 'Midgrade' else 'Regular')
    if cost and comb and r['atvType'] != 'Plug-in Hybrid':
        if key == 'Electricity':
            if float(r['combE'] or 0):
                prices[key].append(cost / (150 * float(r['combE'])))
        else:
            prices[key].append(cost * comb / 15000)
    if cost:
        avg5.append(cost * 5 + num(r['youSaveSpend']))
    years[int(r['year'])].append([
        int(r['id']), r['make'], r['model'], r['trany'], num(r['cylinders']), num(r['displ'], float), r['drive'],
        CLASS_FIX.get(r['VClass'], r['VClass']), fuel, r['atvType'], num(r['city08']), num(r['highway08']), comb,
        num(r['combA08']), cost, num(r['co2TailpipeGpm']), num(r['feScore']), num(r['ghgScore']), num(r['range']),
        num(r['combE'], float), num(r['charge240'], float), r['evMotor'], 1 if r['tCharger'] == 'T' else 0])
for y in years:
    years[y].sort(key=lambda v: (v[1].lower(), v[2].lower(), v[0]))
ys = sorted(years)
now = datetime.now(ZoneInfo('America/Los_Angeles'))
saved = datetime.strptime(DATA_STAMP[:8], '%Y%m%d').strftime('%B %-d, %Y')
# the model year the site's own lists featured when it went down; 2027 was still being added
current = 2026
meta = dict(years={str(y): len(years[y]) for y in ys}, current=current, saved=saved, stamp=DATA_STAMP,
            makes=sorted({v[1] for y in ys for v in years[y]}, key=str.lower),
            classes=sorted({v[7] for y in ys for v in years[y]}),
            prices={k: round(statistics.median(prices[k]), 2) for k in
                    ('Regular', 'Midgrade', 'Premium', 'Diesel', 'CNG', 'Hydrogen', 'Electricity') if prices[k]},
            avg5=statistics.median(avg5), tipPrice=4.00)

if pub.exists():
    shutil.rmtree(pub)
for d in ('assets', 'data', 'years'):
    (pub / d).mkdir(parents=True)
for f in (root / 'src').iterdir():
    if f.suffix in ('.css', '.js', '.svg', '.png'):
        shutil.copy(f, pub / 'assets' / f.name)


def dump(path, obj):
    path.write_text(json.dumps(obj, separators=(',', ':'), ensure_ascii=False))


dump(pub / 'data' / 'meta.json', meta)
for y in ys:
    dump(pub / 'data' / f'y{y}.json', dict(cols=COLS, rows=years[y]))

# ---------- page shell ----------
NAV = [('index.html', 'Home'), ('find.html', 'Find a Car'), ('compare.html', 'Compare'), ('search.html', 'Power Search'),
       ('best.html', 'Best & Worst'), ('calculators.html', 'Calculators'), ('mympg.html', 'My MPG'),
       ('tips.html', 'Gas Mileage Tips'), ('electric.html', 'Hybrids & Electrics'), ('guides.html', 'Guides'), ('about.html', 'About')]
stamp_iso = now.strftime('%Y-%m-%dT%H:%M') + now.strftime('%z')[:-2] + ':' + now.strftime('%z')[-2:]
stamp = f'<p>Last updated <time datetime="{stamp_iso}">{now.strftime("%B %-d, %Y, %-I:%M %p %Z")}</time></p>'
# src/a11y.txt holds the date the accessibility checks last passed; delete it to take the statement down
a11y = root / 'src' / 'a11y.txt'
A11Y = STATEMENT = ''
if a11y.exists():
    checked = datetime.strptime(a11y.read_text().strip(), '%Y-%m-%d')
    STATEMENT = ('Meets WCAG 2.2 Level AA accessibility (and WCAG 2.1 AA and 2.0 AA), checked '
                 f'<time datetime="{checked:%Y-%m-%d}">{checked:%B %-d, %Y}</time> by automated tests and manual review.')
    A11Y = f'<!-- explorer-checks:note -->\n<p class="explorer-checks-note">{STATEMENT}</p>\n<!-- /explorer-checks:note -->\n'
# The studio's web server adds a cookieless Matomo tag (_caddy/inject/matomo.caddy). Its inline script is allowed
# by hash: if the studio changes that tag, update the hash here or Matomo stops counting this explorer.
MATOMO = 'https://apollo.archive.org'
MATOMO_TAG = "'sha256-oUkQpwr/1oQ3HOVfTwJZKFLjHZ6JN9btp5Uy2f2K7Cg='"
CSP = (f"default-src 'none'; script-src 'self' {MATOMO_TAG} {MATOMO}/matomo.js; style-src 'self'; img-src 'self' {MATOMO}/matomo.php; "
       f"connect-src 'self' {MATOMO}/matomo.php; form-action 'self'; base-uri 'self'")
written = []


def page(path, key, title, body, nav=None, desc=DESC):
    r = '../' * path.count('/')
    items = ''.join(f'<li><a href="{r}{u}"{" aria-current=page" if u == (nav or path) else ""}>{h(t)}</a></li>' for u, t in NAV)
    (pub / path).write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{h(title)}</title>
<meta name="description" content="{h(desc)}">
<link rel="stylesheet" href="{r}assets/style.css">
<script src="{r}assets/app.js" defer></script>
</head>
<body data-page="{key}" data-root="{r}">
<a class="skip" href="#main">Skip to main content</a>
<div class="wrap strip">A Wayback Machine Labs experiment: an independent archive copy, not the official U.S. government website.</div>
<header class="mast"><div class="wrap">
<a class="brand" href="{r}index.html"><b>FuelEconomy.gov, Rebuilt</b><span>fuel economy information, saved by the Wayback Machine</span></a>
<a class="ia" href="https://archive.org/"><img src="{r}assets/internet-archive.png" alt="Internet Archive" width="46" height="46"></a>
</div></header>
<nav class="bar" aria-label="Main"><ul>{items}</ul></nav>
<main id="main" class="wrap">
<p id="status" class="sr" role="status"></p>
{body}
</main>
<footer class="foot">
<p>A Wayback Machine Labs experiment, Internet Archive. Not an official publication of the U.S. Department of Energy, the U.S. Environmental Protection Agency or the U.S. government.</p>
<p>Feedback? <a href="mailto:info@archive.org?subject={quote(TITLE)}">Email us</a></p>
{A11Y}{stamp}
</footer>
</body>
</html>
''')
    written.append(path)


def sub(name, key, body):
    page(name + '.html', key, f'{dict(NAV)[name + ".html"]} — {TITLE}', body)


NOJS = '<noscript><p class="notice">This tool needs JavaScript. You can still browse <a href="find.html#years">every model year</a>.</p></noscript>'


def lst(items):
    return '<ul>' + ''.join(f'<li><a href="{h(u)}">{h(t)}</a></li>' for u, t in items) + '</ul>'


def col(title, links, img=None):
    pic = f'<img src="assets/{img}.svg" alt="" width="216" height="118">' if img else ''
    return f'<section><h2>{h(title)}</h2>{pic}{lst(links)}</section>'


n = len(rows)
page('index.html', 'home', TITLE, f'''
<p class="notice">FuelEconomy.gov, run for the U.S. Department of Energy and the Environmental Protection Agency, has shown a “down for maintenance” notice since mid-December 2026. This copy is built from pages and data the <a href="https://web.archive.org/">Wayback Machine</a> saved before then.</p>
<div class="hero"><div class="box">
<h1>{TITLE}</h1>
<p>Look up the gas mileage of {n:,} car and truck versions, model years {ys[0]} to {ys[-1]}.</p>
<div id="picker"></div>
<a id="go" class="btn" href="find.html" hidden>See fuel economy</a>
{NOJS}
</div></div>
<div class="cols">
{col("Find & Compare Cars", [("find.html", "Find a car"), ("compare.html", "Compare side-by-side"), ("search.html", "Power search")], "col-find")}
{col("Save Money", [("calculators.html#trip-h", "Trip calculator"), ("calculators.html#saver-h", "Fuel savings calculator"), ("mympg.html", "Calculate your MPG")], "col-cost")}
{col("Gas Mileage Tips", [("tips.html#driving", "Driving more efficiently"), ("tips.html#maintain", "Keeping your car in shape"), ("tips.html#cold", "Fuel economy in cold weather")], "col-tips")}
{col("Hybrids & Electrics", [("search.html?from=%d&to=%d&type=Hybrid" % (current, ys[-1]), "Hybrids"), ("search.html?from=%d&to=%d&type=Plug-in+Hybrid" % (current, ys[-1]), "Plug-in hybrids"), ("search.html?from=%d&to=%d&type=EV" % (current, ys[-1]), "All-electric vehicles")], "col-ev")}
</div>
<div class="cols text">
{col("Quick Picks", [("best.html", f"{current} best and worst"), ("best.html?year=%d&ev=1" % current, "Most efficient, with electrics"), ("find.html#years", "All model years")])}
{col("Fuel Economy Guides", [("guides.html", "Yearly guides (PDF)")])}
{col("Know Your MPG", [("tips.html#factors", "What affects fuel economy"), ("calculators.html#speed-h", "What speeding costs"), ("tips.html#planning", "Planning and combining trips")])}
{col("Original Pages", [(wb(""), "Home page, December 2026"), (wb("feg/findacar.shtml"), "Find a Car"), (f"https://web.archive.org/web/2026*/{SITE}*", "Every saved address")])}
</div>''')

year_links = '<ul class="years">' + ''.join(f'<li><a href="years/{y}.html">{y}</a></li>' for y in reversed(ys)) + '</ul>'
sub('find', 'find', f'''<h1>Find a Car</h1>
<p>Choose a year, make and model to see its gas mileage and fuel cost.</p>
<div id="picker"></div>{NOJS}
<div id="settings"></div>
<div id="results"></div>
<h2 id="years">Browse by model year</h2>{year_links}''')

page('car.html', 'car', f'Vehicle — {TITLE}', f'<div id="settings"></div><div id="results"><h1>Vehicle</h1>{NOJS}</div>', nav='find.html')

sub('compare', 'compare', f'''<h1>Compare Side-by-Side</h1>
<p>Compare up to 4 vehicles.</p>
<div id="settings"></div><div id="results">{NOJS}</div>
<div id="add"><h2>Add a vehicle</h2><div id="picker"></div><div id="choices"></div></div>''')


def field(idn, label, control):
    return f'<div><label for="{idn}">{h(label)}</label>{control}</div>'


def select(idn, name, opts=''):
    return f'<select id="{idn}" name="{name}">{opts}</select>'


def opts(pairs):
    return ''.join(f'<option value="{h(v)}">{h(t)}</option>' for v, t in pairs)


sub('search', 'search', f'''<h1>Power Search</h1>
<form id="search"><div class="form">
{field("q", "Words in make or model", '<input id="q" name="q" type="search">')}
{field("from", "From year", select("from", "from"))}{field("to", "To year", select("to", "to"))}
{field("make", "Make", select("make", "make"))}{field("vclass", "Vehicle class", select("vclass", "vclass"))}
{field("type", "Type", select("type", "type", opts([("", "Any type"), ("gas", "Gasoline only"), ("Hybrid", "Hybrid"), ("Plug-in Hybrid", "Plug-in hybrid"), ("EV", "All-electric"), ("Diesel", "Diesel"), ("FCV", "Fuel cell"), ("FFV", "Flex fuel (E85)"), ("CNG", "Natural gas")])))}
{field("drive", "Drive", select("drive", "drive", opts([("", "Any drive"), ("Front", "Front-wheel"), ("Rear", "Rear-wheel"), ("All", "All-wheel"), ("4-Wheel", "4-wheel")])))}
{field("min", "At least (combined MPG)", '<input id="min" name="min" type="number" min="0">')}
{field("sort", "Sort by", select("sort", "sort", opts([("mpg", "Highest MPG"), ("cost", "Lowest fuel cost"), ("new", "Newest"), ("name", "Name")])))}
<div><button type="submit">Search</button></div></div></form>{NOJS}
<div id="settings"></div><div id="results"></div>''')

sub('best', 'best', f'''<h1>Best and Worst Fuel Economy</h1>
<p>One entry per model, ranked by combined rating.</p>
<form id="best"><div class="form">
{field("year", "Model year", select("year", "year"))}{field("vclass", "Vehicle class", select("vclass", "vclass"))}
<div><label><input type="checkbox" name="ev">Include all-electric vehicles</label></div></div></form>{NOJS}
<div id="results"></div>
<p><a href="{wb("feg/best-worst.shtml")}">The original best and worst page in the Wayback Machine</a></p>''')


def numfield(idn, name, label, val='', step='any'):
    return field(idn, label, f'<input id="{idn}" name="{name}" type="number" min="0" step="{step}" value="{val}" inputmode="decimal">')


def calc(idn, title, intro, fields):
    return (f'<section class="panel" aria-labelledby="{idn}-h"><h2 id="{idn}-h">{title}</h2><div class="in"><p>{intro}</p>'
            f'<form id="{idn}"><div class="form">{fields}</div></form><p class="big" id="{idn}-out" role="status"></p></div></section>')


sub('calculators', 'calculators', '<h1>Calculators</h1>' + NOJS
    + calc('trip', 'Trip Calculator', 'What will the fuel for a trip cost?',
           numfield('t-miles', 'miles', 'Miles one way', 200) + numfield('t-mpg', 'mpg', 'Your MPG', 25) + numfield('t-price', 'price', 'Fuel price, $ per gallon')
           + '<div><label><input type="checkbox" name="round">Round trip</label></div>')
    + calc('saver', 'Fuel Savings Calculator', 'What would a more efficient vehicle save?',
           numfield('v-a', 'a', 'First vehicle, MPG', 22) + numfield('v-b', 'b', 'Second vehicle, MPG', 35) + numfield('v-miles', 'miles', 'Miles a year') + numfield('v-price', 'price', 'Fuel price, $ per gallon'))
    + calc('speed', 'What Speeding Costs',
           'The site’s rule of thumb: each 5 mph you drive over 50 mph is like paying an additional $0.28 per gallon when gas is $4.00.',
           field('s-mph', 'Highway speed', select('s-mph', 'mph', opts([(v, f"{v} mph") for v in (55, 60, 65, 70, 75, 80)]))) + numfield('s-price', 'price', 'Fuel price, $ per gallon')))

sub('mympg', 'mympg', f'''<h1>My MPG</h1>
<p>Fill your tank, then at the next fill-up note the miles driven and the gallons it took. Your log stays in this browser and is not sent anywhere.</p>
<form id="log"><div class="form">
{field("date", "Date", '<input id="date" name="date" type="date" required>')}
{field("miles", "Miles since last fill-up", '<input id="miles" name="miles" type="number" min="1" step="any" required>')}
{field("gal", "Gallons added", '<input id="gal" name="gal" type="number" min="0.1" step="any" required>')}
<div><button type="submit">Add fill-up</button></div></div></form>{NOJS}
<div id="results"></div>''')

tips = json.loads((root / 'data' / 'tips.json').read_text())
body = '<h1>Gas Mileage Tips</h1><p>Advice from the site, as the Wayback Machine saved it. Dollar figures are the site’s own and use the fuel prices it assumed then.</p><ul class="years">'
body += ''.join(f'<li><a href="#{k}">{h(t["title"])}</a></li>' for k, t in tips.items()) + '</ul>'
for k, t in tips.items():
    body += f'<section class="panel" aria-labelledby="{k}"><h2 id="{k}">{h(t["title"])}</h2><div class="in">'
    inlist = False
    for kind, text in t['blocks']:
        if (kind == 'li') != inlist:
            body += '<ul>' if kind == 'li' else '</ul>'
            inlist = kind == 'li'
        tag = {'h': 'h3', 'p': 'p', 'li': 'li'}[kind]
        body += f'<{tag}>{h(text)}</{tag}>'
    body += ('</ul>' if inlist else '') + f'<p class="note"><a href="{wb("feg/" + t["page"], t["stamp"])}">Original page with its sources, in the Wayback Machine</a></p></div></section>'
sub('tips', 'tips', body)


def top_table(atv, caption, col_label, value):
    pool = [dict(zip(COLS, v), year=y) for y in (current,) for v in years[y] if v[9] == atv]
    pool.sort(key=lambda c: -c[value])
    seen, out = set(), ''
    for c in pool:
        k = (c['make'], c['model'])
        if k in seen or not c[value]:
            continue
        seen.add(k)
        out += (f'<tr><td><a href="car.html?y={c["year"]}&amp;id={c["id"]}">{c["year"]} {h(c["make"])} {h(c["model"])}</a></td>'
                f'<td class="n">{c[value]}</td></tr>')
        if len(seen) == 10:
            break
    return (f'<div class="scroll"><table><caption>{caption}</caption><thead><tr><th scope="col">Vehicle</th>'
            f'<th scope="col" class="n">{col_label}</th></tr></thead><tbody>{out}</tbody></table></div>')


sub('electric', 'electric', f'''<h1>Hybrids &amp; Electrics</h1>
<div class="pair">
<section><h2>Hybrids</h2><p>A gasoline engine helped by an electric motor. The battery is charged by the engine and by braking, not from a wall outlet.</p>
{top_table("Hybrid", f"Most efficient {current} hybrids", "Combined MPG", "comb")}
<p><a href="search.html?from={current}&amp;to={ys[-1]}&amp;type=Hybrid">All {current}–{ys[-1]} hybrids</a></p></section>
<section><h2>All-Electric Vehicles</h2><p>Run only on electricity stored in a battery. MPGe (miles per gallon of gasoline-equivalent) compares their efficiency with gasoline cars: 33.7 kWh counts as one gallon.</p>
{top_table("EV", f"Longest-range {current} electrics", "Range, miles", "range")}
<p><a href="search.html?from={current}&amp;to={ys[-1]}&amp;type=EV">All {current}–{ys[-1]} electrics</a></p></section>
</div>
<h2>Plug-in Hybrids</h2><p>Can be charged from an outlet to drive some miles on electricity, then run like a hybrid.</p>
<p><a href="search.html?from={current}&amp;to={ys[-1]}&amp;type=Plug-in+Hybrid">All {current}–{ys[-1]} plug-in hybrids</a></p>
<h2>Original pages in the Wayback Machine</h2>
{lst([(wb("feg/hybridtech.shtml"), "How hybrids work"), (wb("feg/phevtech.shtml"), "Plug-in hybrids"), (wb("feg/evtech.shtml"), "All-electric vehicles")])}''')

guides = json.loads((root / 'data' / 'guides.json').read_text())
for y, ts, u in guides:
    # harvested from a Wayback Machine index search: stop rather than link to anything unexpected
    if not (re.fullmatch(r'(19|20)\d\d', str(y)) and re.fullmatch(r'\d{14}', ts)
            and re.fullmatch(rf'https?://(www\.)?fueleconomy\.gov(:80)?/feg/+pdfs/guides/FEG{y}\.pdf', u)):
        raise SystemExit(f'data/guides.json: unexpected entry {y!r} {ts!r} {u!r}')
sub('guides', 'guides', '<h1>Fuel Economy Guides</h1><p>The yearly printed guide, as PDF files saved by the Wayback Machine. Guides for 1978 to 1999 were not found.</p>'
    + lst([(f'https://web.archive.org/web/{ts}/{u}', f'{y} Fuel Economy Guide (PDF)' + (', preliminary' if y == 2027 else '')) for y, ts, u in reversed(guides)]))

sub('about', 'about', f'''<h1>About {TITLE}</h1>
<h2>The project</h2>
<p>FuelEconomy.gov was the U.S. government’s website for fuel economy information, run by Oak Ridge National Laboratory for the Department of Energy and the Environmental Protection Agency. In mid-December 2026 it began showing a “down for maintenance” notice. This site puts its vehicle data and core advice back within reach, in a layout modeled on the original. It is an experiment, and not a government website.</p>
<h2>Source of materials</h2>
<p>Everything comes from copies saved by the <a href="https://web.archive.org/">Wayback Machine</a>:</p>
<ul>
<li>Vehicle ratings: the site’s <a href="https://web.archive.org/web/{DATA_STAMP}/{SITE}feg/epadata/vehicles.csv.zip">vehicle data file</a>, saved {saved}.</li>
<li>Gas mileage tips: the site’s pages as saved for December 2026.</li>
<li>Yearly guides: links to saved PDF files.</li>
<li>Design: modeled on the <a href="{wb("")}">home page saved December 9, 2026</a>. The pictures here are new drawings.</li>
</ul>
<h2>Dates covered</h2><p>Model years {ys[0]} to {ys[-1]}: {n:,} vehicle versions. Years after {current} were still being added when the data was saved.</p>
<h2>About the numbers</h2>
<ul>
<li>MPG ratings are EPA estimates, adjusted by the agencies for older years, so they can differ from the window sticker of the time.</li>
<li>Annual fuel cost assumes 15,000 miles, 55% city driving and the data file’s fuel prices until you change them under “Personalize fuel costs”. For plug-in hybrids, changed numbers give only a rough estimate.</li>
<li>Savings and spending compare 5 years of fuel with the average new vehicle.</li>
</ul>
<h2>What is left out</h2>
<p>Vehicle photos, safety ratings, owner-reported MPG, gas station prices, the Spanish pages and several of the site’s calculators. Links to saved originals may lead to pages whose interactive parts no longer work.</p>
{f"<h2>Accessibility</h2><p>{STATEMENT}</p>" if STATEMENT else ""}
<h2>How it was built</h2>
<p>Plain HTML, CSS and JavaScript, generated by Python from the saved files. Visits are counted with analytics that set no cookies. Your fuel prices, compare list and fill-up log stay in your browser.</p>
<p>This site was made by Claude, an AI model made by Anthropic, working in Claude Code at the direction of Mark Graham (Internet Archive). Mark Graham decided what it should be and what it should cover; Claude did the research and wrote the code.</p>
<p>Web archives are welcome to capture this site. If your crawler has trouble capturing it, contact info@archive.org.</p>''')

for y in ys:
    trs = ''.join(
        f'<tr><td><a href="../car.html?y={y}&amp;id={v[0]}">{h(v[1])} {h(v[2])}</a></td><td>{h(", ".join(x for x in (f"{v[5]} L" if v[5] else "", f"{v[4]} cyl" if v[4] else "", v[3], v[8]) if x))}</td>'
        f'<td class="n">{v[10]}</td><td class="n">{v[11]}</td><td class="n">{v[12]}</td></tr>' for v in years[y])
    note = ' Electric and plug-in vehicles are rated in MPGe.' if y > 2010 else ''
    page(f'years/{y}.html', 'year', f'{y} vehicles — {TITLE}',
         f'<p class="crumbs"><a href="../find.html#years">All model years</a></p><h1>{y} Fuel Economy</h1><p>{len(years[y]):,} vehicle versions.{note}</p>'
         f'<div class="scroll"><table><thead><tr><th scope="col">Vehicle</th><th scope="col">Engine, transmission, fuel</th><th scope="col" class="n">City</th><th scope="col" class="n">Highway</th><th scope="col" class="n">Combined</th></tr></thead><tbody>{trs}</tbody></table></div>',
         nav='find.html', desc=f'Gas mileage of every {y} model year car and truck.')

(pub / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                 + ''.join(f'<url><loc>{BASE}{p}</loc></url>' for p in written if p != 'car.html') + '</urlset>\n')
(pub / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
print(f'{n:,} vehicles, {len(written)} pages, current year {current}, prices {meta["prices"]}, avg5 {meta["avg5"]}')
