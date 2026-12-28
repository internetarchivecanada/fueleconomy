# FuelEconomy.gov, Rebuilt

Look up and compare the gas mileage of 50,744 car and truck versions, model years 1984 to 2027, from the Wayback Machine's
copy of FuelEconomy.gov (U.S. DOE and EPA; run by Oak Ridge National Laboratory), which began showing a maintenance notice
in mid-December 2026. A Wayback Machine Labs experiment.

Live: https://wayback-labs.sf.archive.org/fueleconomy/ (studio static tile; Caddy serves `public/`).

## How it was built

- `data/vehicles.csv.zip`: the site's vehicle data file, Wayback capture `20261129155802` of
  `https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip`.
- `data/tips.json`: text of the gas mileage pages (captures for 1 December 2026), made by `tools/extract_tips.py`.
- `data/guides.json`: for each year, the largest saved PDF of the Fuel Economy Guide found in a CDX search of
  `fueleconomy.gov/feg/pdfs/guides/FEG*` on 28 December 2026.
- `build.py` (Python standard library) writes `public/`, with the templates; `src/` holds the style, script and drawings.
  The layout and colors follow the home page captured 9 December 2026. No photos or agency seals are reused.
- `public/` is committed, so a deploy needs no build on the studio.

Built by Claude (Anthropic), working in Claude Code at the direction of Mark Graham, Internet Archive.

## Run on your own Mac

```
python3 build.py && python3 -m http.server -d public 8000
```

## Change and deploy

Edit, run `python3 build.py`, commit (including `public/`), push to `main`, then deploy as in `DEPLOY.md` in the
`waybacklabs` repo. The tile entry is `tiles/fueleconomy.menu` and `covers/fueleconomy-cover.jpg` there; `.menu` here is a
copy of the same line.
