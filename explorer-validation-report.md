# Explorer validation report: FuelEconomy.gov, Rebuilt

| | |
|---|---|
| Live | https://wayback-labs.sf.archive.org/fueleconomy/ |
| Repository | https://github.com/internetarchivecanada/fueleconomy |
| Commit checked | `41da2fe` (with the fixes and accessibility statement; not yet pushed or deployed) |
| Date | December 28, 2026 |
| Checker | explorer-checks 2026.11.30.1, axe-core 4.14.1 |
| Pages | 13 views (listed in security-accessibility-checks.md) |

## Summary

| Category | Must fix | Fixed this run | Issues filed |
|---|---:|---:|---|
| Accessibility | 0 | 23 findings, from 9 causes | none |
| Security | 0 | 1 | none |
| Code validity | 0 | 0 | none |
| Best practices: missing element | not checked (design checker not run) | | none |

## Findings, all fixed on the `explorer-checks` branch

| What was wrong | Category |
|---|---|
| Footer "Email us" link marked only by color | Accessibility, 1.4.1 |
| Links too small to tap comfortably | Accessibility, 2.5.8 |
| Choosing a model on Compare reloaded the page | Accessibility, 3.2.2 |
| Focus jumped to the top after "Show 50 more" and removing a fill-up | Accessibility, 2.4.3 |
| Compare bar hid focused controls | Accessibility, 2.4.11 |
| Focus outline under 3:1 | Accessibility, 1.4.11 |
| Confusing compare button names | Accessibility, 4.1.2 |
| Silent or oversized announcements | Accessibility, 4.1.3 |
| Harvested guide links not checked at build time | Security, A08:2025, ASVS V2 |

The live site still runs commit `463339f`, which has these problems, until the branch is merged and deployed.

## Looked at, not failing

- **Code validity:** HTML parses, data files load, links resolve. Four style advisories in the Python.
- **Security:** no secrets, no dependencies, no third-party code; the script never uses innerHTML. Four advisories about `subprocess` in the cover-drawing script, which only takes its own fixed input.
- **Accessibility:** no sideways overflow at 320 px, at 640 px or with wider text spacing; text contrast, labels, page titles and language are in order.

## Not decided, for the owners

- A made-up address such as `car.html?y=__proto__` shows "data did not load" instead of "Vehicle not found". Harmless, not counted.

## Could not check

- The studio host itself (ports, TLS, accounts, backups).
- Testing with a screen reader or with people who use assistive technology.
