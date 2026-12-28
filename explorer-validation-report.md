# Explorer validation report: FuelEconomy.gov, Rebuilt

| | |
|---|---|
| Live | https://wayback-labs.sf.archive.org/fueleconomy/ |
| Repository | https://github.com/internetarchivecanada/fueleconomy |
| Commit checked | `463339f` |
| Date | December 28, 2026 |
| Checker | explorer-checks 2026.11.30.1, axe-core 4.14.1 |
| Pages | 13 views (listed in security-accessibility-checks.md) |

## Summary

| Category | Must fix | Issues filed |
|---|---:|---|
| Accessibility | 23 findings, from 9 causes | none |
| Security | 1 | none |
| Code validity | 0 | none |
| Best practices: missing element | not checked (design checker not run) | none |

## Findings

| What | Category | Where | Issue |
|---|---|---|---|
| The footer "Email us" link is not underlined, so only color marks it (13 views) | Accessibility, 1.4.1 | src/style.css `.foot a` | not filed |
| Links too small to tap comfortably (compare, best, guides, year pages) | Accessibility, 2.5.8 | src/style.css | not filed |
| Choosing a model on Compare reloads the page by itself | Accessibility, 3.2.2 | src/app.js compare() | not filed |
| Focus jumps to the top after "Show 50 more" and after removing a fill-up | Accessibility, 2.4.3 | src/app.js | not filed |
| The sticky compare bar hides focused controls | Accessibility, 2.4.11 | src/style.css `.tray` | not filed |
| Orange focus outline is under 3:1 | Accessibility, 1.4.11 | src/style.css | not filed |
| Compare buttons announce "pressed" with a changing label, and lose the vehicle name | Accessibility, 4.1.2 | src/app.js | not filed |
| Cost updates are silent on vehicle pages; whole result lists are announced elsewhere | Accessibility, 4.1.3 | src/app.js, build.py | not filed |
| Harvested guide links are not validated at build time | Security, A08:2025, ASVS V2 | build.py | not filed |

## Looked at, not failing

- **Code validity:** HTML parses, data files load, links resolve. Four style advisories in the Python.
- **Security:** no secrets, no dependencies, no third-party code; the script never uses innerHTML. Four advisories about `subprocess` in the cover-drawing script, which only takes its own fixed input.
- **Accessibility:** no sideways overflow at 320 px, at 640 px or with wider text spacing; text contrast, labels, page titles and language are in order.

## Not decided, for the owners

- A made-up address such as `car.html?y=__proto__` shows "data did not load" instead of "Vehicle not found". Harmless, not counted.

## Could not check

- The studio host itself (ports, TLS, accounts, backups).
- Testing with a screen reader or with people who use assistive technology.
