# Security and accessibility checks

**Status: not passing.** 2 of 3 checks have open items. Each one below has a recommended fix. Make the fixes, then re-run the explorer-checks skill. This file is replaced on every run.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/fueleconomy |
| Commit | `463339f064` on `explorer-checks` |
| Date | 2026-12-28 |
| Pages checked | `public/index.html`, `public/find.html?year=2026&make=Toyota&model=Prius`, `public/car.html?y=2026&id=50000`, `public/compare.html?v=2026-50000,2025-48000`, `public/search.html`, `public/best.html`, `public/calculators.html`, `public/mympg.html`, `public/tips.html`, `public/electric.html`, `public/guides.html`, `public/about.html`, `public/years/1984.html` |
| Served from | repository root, served locally |
| Live site (headers) | https://wayback-labs.sf.archive.org/fueleconomy/ |
| Standard | WCAG 2.2 Level AA |
| Security references | OWASP Top 10:2025 and ASVS 5.0.0 |
| Tools | axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Reviewed by | Claude (Claude Sonnet 5.6) via the explorer-checks skill |
| Skill version | 2026.11.30.1 |

## Summary

| Check | Result | Must fix | Needs review | Advisory |
|---|---|---:|---:|---:|
| Code validity | Pass | 0 | 0 | 4 |
| Code security | **Not passing** | 1 | 0 | 4 |
| Accessibility (WCAG 2.2 AA) | **Not passing** | 23 | 0 | 14 |

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

No open items.

## Code security

### `S-5a73f4` The build does not check the guide links it harvested

- **Must fix** · found by review · OWASP A08:2025 · ASVS V2
- **Where:** `build.py: guides section`

```text
data/guides.json (from a Wayback Machine index search) is written into links without checking the date stamp or address. Values are HTML-escaped and always prefixed with https://web.archive.org/.
```

**Recommended fix:** In build.py, stop with an error unless each year is 4 digits, each stamp 14 digits and each address matches https?://(www.)?fueleconomy.gov(:80)?/feg/pdfs/guides/FEG<year>.pdf.

<details><summary>Manual checklist (5 pass, 1 fail, 15 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets | pass | Scanner found none; the code uses no keys or tokens. |
| Untrusted data is escaped | pass | app.js builds every node with el()/textContent and never uses innerHTML; build.py passes data strings through h() (html.escape, quote=True). |
| URLs from data are safe | pass | Links are built from fixed prefixes (car.html, https://web.archive.org/web/) plus ids and stamps. |
| Harvested data is validated | fail | Guide links are not checked (see the finding). Vehicle numbers are coerced by num(), and ids and years must be integers. |
| Third-party code is pinned | n/a | No third-party scripts or libraries. |
| No mixed content | pass | Every resource is served from the explorer itself over https. |
| Dependencies are pinned and maintained | n/a | Python standard library only; no requirements or workflows. |
| Dependencies have no known vulnerabilities | n/a | No dependencies. |
| Third parties a visitor's browser contacts | pass | None found in the repository pages; the live studio adds its own analytics script on the same host. |
| What Pages publishes | n/a | No GitHub Pages; the studio serves public/. |
| Server input is validated | n/a | Static files only; no server code. |
| Response headers reflect no CR or LF | n/a | Static files only; no server code. |
| Configuration is safe to serve | n/a | Static files only; no server code. |
| Errors are handled and do not leak | n/a | Static files only; no server code. |
| Commands built from data | n/a | Static files only; no server code. |
| Who can write | n/a | No contributions or uploads. |
| Fetches of submitted URLs | n/a | No contributions or uploads. |
| Scope of writes | n/a | No contributions or uploads. |
| Limits | n/a | No contributions or uploads. |
| Model output is untrusted | n/a | No AI component in the site. |
| Models are pinned | n/a | No models. |

</details>

<details><summary>Cleared on review (1)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `S-dcf408` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/extract_tips.py:22` | The URL is a fixed https://web.archive.org/ string built from two constants in the file (STAMP and the PAGES list); nothing from outside reaches it. |

</details>

## Accessibility (WCAG 2.2 AA)

### `A-0ca2d1` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/about.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-e0d7a4` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/best.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-1a2b78` All touch targets must be 24px large, or leave sufficient space

- **Must fix** · found by axe-core 4.14.1 · WCAG 2.5.8
- **Where:** `/public/best.html target-size`

```text
1 element(s): a[href="car.html?y=2026&id=50108"]
Fix any of the following:
  Target has insufficient size (151px by 17px, should be at least 24px by 24px)
  Target has insufficient space to its closest neighbors. Safe clickable space has a diameter of 19.6px instead of at least 24px.
```

**Recommended fix:** Ensure touch targets have sufficient size and space See https://dequeuniversity.com/rules/axe/4.14/target-size?application=axeAPI

### `A-b10bb2` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/calculators.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-bb87f3` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/car.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-6fe8c0` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/compare.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-0e45a9` All touch targets must be 24px large, or leave sufficient space

- **Must fix** · found by axe-core 4.14.1 · WCAG 2.5.8
- **Where:** `/public/compare.html target-size`

```text
1 element(s): a[href="car.html?y=2026&id=50000"]
Fix any of the following:
  Target has insufficient size (156.1px by 15px, should be at least 24px by 24px)
  Target has insufficient space to its closest neighbors. Safe clickable space has a diameter of 20.2px instead of at least 24px.
```

**Recommended fix:** Ensure touch targets have sufficient size and space See https://dequeuniversity.com/rules/axe/4.14/target-size?application=axeAPI

### `A-81408e` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/electric.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-203283` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/find.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-d7730b` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/guides.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-6aa2a5` All touch targets must be 24px large, or leave sufficient space

- **Must fix** · found by axe-core 4.14.1 · WCAG 2.5.8
- **Where:** `/public/guides.html target-size`

```text
30 element(s): #main > ul > li:nth-child(2) > a; #main > ul > li:nth-child(3) > a; #main > ul > li:nth-child(4) > a; #main > ul > li:nth-child(5) > a; #main > ul > li:nth-child(6) > a
Fix any of the following:
  Target has insufficient size (228.8px by 17px, should be at least 24px by 24px)
  Target has insufficient space to its closest neighbors. Safe clickable space has a diameter of 19.4px instead of at least 24px.
```

**Recommended fix:** Ensure touch targets have sufficient size and space See https://dequeuniversity.com/rules/axe/4.14/target-size?application=axeAPI

### `A-2234c3` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/index.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-54402f` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/mympg.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-a6b7df` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/search.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-5a8b38` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/tips.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-b28a85` Links must be distinguishable without relying on color

- **Must fix** · found by axe-core 4.14.1 · WCAG 1.4.1
- **Where:** `/public/years/1984.html link-in-text-block`

```text
1 element(s): p:nth-child(2) > a
Fix any of the following:
  The link has insufficient color contrast of 1.04:1 with the surrounding text. (Minimum contrast is 3:1, link text: #22608f, surrounding text: #595959)
  The link has no styling (such as underline) to distinguish it from the surrounding text
```

**Recommended fix:** Ensure links are distinguished from surrounding text in a way that does not rely on color See https://dequeuniversity.com/rules/axe/4.14/link-in-text-block?application=axeAPI

### `A-3705d2` All touch targets must be 24px large, or leave sufficient space

- **Must fix** · found by axe-core 4.14.1 · WCAG 2.5.8
- **Where:** `/public/years/1984.html target-size`

```text
1 element(s): a[href$="find.html#years"]
Fix any of the following:
  Target has insufficient size (92.8px by 15px, should be at least 24px by 24px)
  Target has insufficient space to its closest neighbors. Safe clickable space has a diameter of 19px instead of at least 24px.
```

**Recommended fix:** Ensure touch targets have sufficient size and space See https://dequeuniversity.com/rules/axe/4.14/target-size?application=axeAPI

### `A-2ff3e4` Choosing a model on the Compare page reloads the page by itself

- **Must fix** · found by review · WCAG 3.2.2
- **Where:** `src/app.js, compare(): picker callback`

```text
Selecting Model "Prius" (one version) navigated to compare.html?v=2026-49301 with no button press.
```

**Recommended fix:** Never call setList() from a select change: list the version(s) with an "Add" button in #choices, including when there is only one.

### `A-f77be8` Keyboard focus jumps to the top after "Show 50 more" and after removing a fill-up

- **Must fix** · found by review · WCAG 2.4.3
- **Where:** `src/app.js, search() draw() and mympg() draw()`

```text
document.activeElement is BODY after either action.
```

**Recommended fix:** After redrawing, focus the first newly added vehicle link (Power Search) and the next remove button or the date field (My MPG).

### `A-ae04ae` "Add to compare" buttons say both a new label and "pressed", and lose the vehicle name after a click

- **Must fix** · found by review · WCAG 4.1.2
- **Where:** `src/app.js: compareButton(), toggleCompare()`

```text
After one click: text "Remove from compare", aria-pressed="true", aria-label removed.
```

**Recommended fix:** Drop aria-pressed; on each toggle set aria-label to "Add to compare: <vehicle>" or "Remove from compare: <vehicle>".

### `A-15d5a2` Saving your fuel numbers is silent on a vehicle page, and results lists are announced in full elsewhere

- **Must fix** · found by review · WCAG 4.1.3
- **Where:** `src/app.js; build.py: #results`

```text
car.html #results has no live region. On Power Search the live region is the whole list (about 32,000 characters).
```

**Recommended fix:** Remove aria-live from the #results containers and add one role="status" line that says, for example, "661 vehicles found" or "Costs updated".

### `A-5400a6` The sticky compare bar hides focused controls

- **Must fix** · found by review · WCAG 2.4.11
- **Where:** `src/style.css: .tray`

```text
Tabbing through 30 controls on Power Search with a vehicle picked, 6 were under the bar.
```

**Recommended fix:** Add html{scroll-padding-bottom:90px} (and check again at 320 px, where the bar is taller).

### `A-165121` The orange focus outline is too faint

- **Must fix** · found by review · WCAG 1.4.11
- **Where:** `src/style.css: :focus-visible`

```text
#e87b00 is 2.89:1 on white, 2.75:1 on the menu bar and 2.65:1 on the blue header; 3:1 is needed.
```

**Recommended fix:** Use outline colour #b35c00 (4.72:1 on white, 3.78:1 on the selected menu grey) and #ffd166 inside .mast and .tray (5.32:1 on blue).

<details><summary>Manual checklist (30 pass, 7 fail, 14 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Drawings have alt="", the logo has alt "Internet Archive". No charts. |
| 1.3.1 Info and relationships | pass | Real headings, lists, tables with th and scope. The car page skips from h1 to h3 (advisory). |
| 1.3.2 Meaningful sequence | pass | DOM order matches the visual order. |
| 1.4.1 Use of color | pass | Save/spend and Best are words; the current menu item differs by background and has aria-current. |
| 1.4.11 Non-text contrast | fail | Focus outline below 3:1. |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | No sideways overflow on 13 views at 640 px wide or with the text-spacing overrides. |
| 1.4.10 Reflow | pass | No page overflow at 320 px; the compare table scrolls in its own box and holds focusable links. |
| 1.4.3 Contrast (minimum) | pass | Undetermined axe items measured by colour. |
| 2.4.4 Link purpose | pass | Link text names its destination. |
| 2.4.6 Headings and labels | pass | Descriptive. |
| 3.1.1 Language of page | pass | lang="en". |
| 2.1.1 Keyboard | pass | Only native links, buttons, selects, inputs and details. |
| 2.1.2 No keyboard trap | pass | No custom widgets or modals. |
| 2.4.1 Bypass blocks | pass | Skip link, main and nav. |
| 2.4.3 Focus order | fail | Focus lost after Show more and removing a fill-up. |
| 2.4.7 Focus visible | pass | Outline shows on focus (its colour is the 1.4.11 item). |
| 2.4.11 Focus not obscured | fail | Sticky compare bar. |
| 2.5.8 Target size | fail | See the axe target-size findings. |
| 1.4.13 Content on hover or focus | n/a | No tooltips or popups. |
| 2.2.2 Pause, stop, hide | n/a | Nothing moves. |
| 3.2.2 On input | fail | Compare picker navigates on select. |
| 3.3.2 Labels or instructions | pass | Every field has a visible label. |
| 4.1.2 Name, role, value | fail | Compare toggle buttons. |
| 4.1.3 Status messages | fail | See finding. |
| 1.2.2 Captions | n/a | No audio or video. |
| 1.2.3 / 1.2.5 Audio description | n/a | No video. |
| 1.4.2 Audio control | n/a | No sound. |
| 1.3.3 Sensory characteristics | pass | No instructions rely on shape or position. |
| 1.3.4 Orientation | pass | No orientation lock. |
| 1.3.5 Identify input purpose | n/a | No personal-detail fields. |
| 1.4.5 Images of text | pass | Text is text; logo excepted. |
| 2.1.4 Character key shortcuts | n/a | None. |
| 2.2.1 Timing adjustable | n/a | No time limits. |
| 2.3.1 Three flashes or below threshold | pass | Nothing flashes. |
| 2.4.2 Page titled | pass | Each page has its own title. |
| 2.4.5 Multiple ways | pass | Menu, search and year lists. |
| 2.5.1 Pointer gestures | n/a | None. |
| 2.5.2 Pointer cancellation | pass | Native click behaviour. |
| 2.5.3 Label in name | pass | aria-labels begin with the visible text; the fill-up remove button shows only a symbol. |
| 2.5.4 Motion actuation | n/a | None. |
| 2.5.7 Dragging movements | n/a | None. |
| 3.1.2 Language of parts | n/a | All English. |
| 3.2.1 On focus | pass | Focus changes nothing. |
| 3.2.3 Consistent navigation | pass | Same menu on every page. |
| 3.2.4 Consistent identification | pass | Same names throughout. |
| 3.2.6 Consistent help | pass | Feedback link in every footer. |
| 3.3.1 Error identification | pass | Errors are stated in text. |
| 3.3.3 Error suggestion | pass | Messages say what to fill in. |
| 3.3.4 Error prevention (legal, financial, data) | n/a | Nothing is submitted. |
| 3.3.7 Redundant entry | pass | Nothing asked twice. |
| 3.3.8 Accessible authentication (minimum) | n/a | No sign-in. |

</details>

<details><summary>Cleared on review (9)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `A-674140` | Elements must meet minimum color contrast ratio thresholds | `/public/index.html color-contrast` | the hero box is 96% white over the drawing; its #1a558f heading and #333 text stay well above 4.5:1 |
| `A-0951e6` | Elements must meet minimum color contrast ratio thresholds | `/public/search.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-431fe3` | Elements must meet minimum color contrast ratio thresholds | `/public/best.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-322c8c` | Elements must meet minimum color contrast ratio thresholds | `/public/calculators.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-a89c81` | Elements must meet minimum color contrast ratio thresholds | `/public/tips.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-c1f618` | Elements must meet minimum color contrast ratio thresholds | `/public/electric.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-a8e203` | Elements must meet minimum color contrast ratio thresholds | `/public/guides.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-89085f` | Elements must meet minimum color contrast ratio thresholds | `/public/about.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |
| `A-ac6839` | Elements must meet minimum color contrast ratio thresholds | `/public/years/1984.html color-contrast` | axe could not measure these because the sticky compare bar lay over them; they use #333, #595959, #22608f or #1a558f on white or near-white, all above 4.5:1 |

</details>

## Advisory (22)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `V-9ecab6` | validity | Multiple imports on one line | `build.py:3` |  | Split imports |
| `V-5c8cb8` | validity | `re` imported but unused | `build.py:3` |  | Remove unused import: `re` |
| `V-2742e3` | validity | Multiple imports on one line | `cover/make.py:3` |  | Split imports |
| `V-8930bb` | validity | Multiple imports on one line | `tools/extract_tips.py:3` |  | Split imports |
| `S-87d041` | security | Consider possible security implications associated with the subprocess module. | `cover/make.py:3` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-076d98` | security | subprocess call - check for execution of untrusted input. | `cover/make.py:22` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-a91e72` | security | Starting a process with a partial executable path | `cover/make.py:47` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b607_start_process_with_partial_path.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-8b1a50` | security | subprocess call - check for execution of untrusted input. | `cover/make.py:47` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `A-e46c83` | accessibility | All page content should be contained by landmarks | `/public/index.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-7165be` | accessibility | All page content should be contained by landmarks | `/public/find.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-ca846b` | accessibility | Heading levels should only increase by one | `/public/car.html heading-order` |  | Ensure the order of headings is semantically correct See https://dequeuniversity.com/rules/axe/4.14/heading-order?application=axeAPI |
| `A-84ea52` | accessibility | All page content should be contained by landmarks | `/public/car.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-05611b` | accessibility | All page content should be contained by landmarks | `/public/compare.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-e5da93` | accessibility | All page content should be contained by landmarks | `/public/search.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-6119e7` | accessibility | All page content should be contained by landmarks | `/public/best.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-3cd5cd` | accessibility | All page content should be contained by landmarks | `/public/calculators.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-12ce52` | accessibility | All page content should be contained by landmarks | `/public/mympg.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-9cfb63` | accessibility | All page content should be contained by landmarks | `/public/tips.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-1a943b` | accessibility | All page content should be contained by landmarks | `/public/electric.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-c8a64c` | accessibility | All page content should be contained by landmarks | `/public/guides.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-d32877` | accessibility | All page content should be contained by landmarks | `/public/about.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-1b16a8` | accessibility | All page content should be contained by landmarks | `/public/years/1984.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |

<!-- explorer-checks:state {"passing": false, "date": "2026-12-28", "commit": "463339f06401b612d004ece673b82c152214a262", "open": ["A-0ca2d1", "A-0e45a9", "A-15d5a2", "A-165121", "A-1a2b78", "A-203283", "A-2234c3", "A-2ff3e4", "A-3705d2", "A-5400a6", "A-54402f", "A-5a8b38", "A-6aa2a5", "A-6fe8c0", "A-81408e", "A-a6b7df", "A-ae04ae", "A-b10bb2", "A-b28a85", "A-bb87f3", "A-d7730b", "A-e0d7a4", "A-f77be8", "S-5a73f4"], "titles": {"A-2234c3": "Links must be distinguishable without relying on color", "A-203283": "Links must be distinguishable without relying on color", "A-bb87f3": "Links must be distinguishable without relying on color", "A-6fe8c0": "Links must be distinguishable without relying on color", "A-0e45a9": "All touch targets must be 24px large, or leave sufficient space", "A-a6b7df": "Links must be distinguishable without relying on color", "A-e0d7a4": "Links must be distinguishable without relying on color", "A-1a2b78": "All touch targets must be 24px large, or leave sufficient space", "A-b10bb2": "Links must be distinguishable without relying on color", "A-54402f": "Links must be distinguishable without relying on color", "A-5a8b38": "Links must be distinguishable without relying on color", "A-81408e": "Links must be distinguishable without relying on color", "A-d7730b": "Links must be distinguishable without relying on color", "A-6aa2a5": "All touch targets must be 24px large, or leave sufficient space", "A-0ca2d1": "Links must be distinguishable without relying on color", "A-b28a85": "Links must be distinguishable without relying on color", "A-3705d2": "All touch targets must be 24px large, or leave sufficient space", "A-2ff3e4": "Choosing a model on the Compare page reloads the page by itself", "A-f77be8": "Keyboard focus jumps to the top after \"Show 50 more\" and after removing a fill-up", "A-5400a6": "The sticky compare bar hides focused controls", "A-165121": "The orange focus outline is too faint", "A-ae04ae": "\"Add to compare\" buttons say both a new label and \"pressed\", and lose the vehicle name after a click", "A-15d5a2": "Saving your fuel numbers is silent on a vehicle page, and results lists are announced in full elsewhere", "S-5a73f4": "The build does not check the guide links it harvested"}} -->
