# Security and accessibility checks

**Status: passing.** All three checks passed on 2026-12-28 at commit `36081f822b`. Nothing is open. Advisory items below are optional.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/fueleconomy |
| Commit | `36081f822b` on `explorer-checks` |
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
| Code validity | Pass | 0 | 0 | 3 |
| Code security | Pass | 0 | 0 | 4 |
| Accessibility (WCAG 2.2 AA) | Pass | 0 | 0 | 14 |

## Standards met

Checked December 28, 2026 at commit `36081f822b`, on the pages listed above:

- **WCAG 2.2 Level AA**: every Level A and AA success criterion, by automated tests and a manual review of each criterion (checklists under each check below).
- **WCAG 2.1 Level AA** and **WCAG 2.0 Level AA**, which WCAG 2.2 includes. 4.1.1 Parsing, dropped from 2.2 but still in 2.0 and 2.1, is covered by the code validity check (no HTML parse errors, no duplicate ids).
- These are the web content requirements of **Section 508** (US federal; WCAG 2.0 AA) and **EN 301 549** clause 9 (WCAG 2.1 AA).
- Security was checked against the OWASP Top 10:2025 risks and ASVS 5.0.0 chapters that apply to an explorer; each finding and checklist item names its category. That is not an ASVS verification at any level.

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

No open items.

## Code security

No open items.

<details><summary>Manual checklist (6 pass, 0 fail, 15 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets | pass | Scanner found none; the code uses no keys or tokens. |
| Untrusted data is escaped | pass | app.js builds every node with el()/textContent and never uses innerHTML; build.py passes data strings through h() (html.escape, quote=True). |
| URLs from data are safe | pass | Links are built from fixed prefixes (car.html, https://web.archive.org/web/) plus ids and stamps. |
| Harvested data is validated | pass | The build stops on an unexpected guide year, stamp or address. Vehicle numbers are coerced by num(), and ids and years must be integers. |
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

No open items.

<details><summary>Manual checklist (37 pass, 0 fail, 14 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Drawings have alt="", the logo has alt "Internet Archive". No charts. |
| 1.3.1 Info and relationships | pass | Real headings, lists, tables with th and scope. The car page skips from h1 to h3 (advisory). |
| 1.3.2 Meaningful sequence | pass | DOM order matches the visual order. |
| 1.4.1 Use of color | pass | Save/spend and Best are words; the current menu item differs by background and has aria-current. |
| 1.4.11 Non-text contrast | pass | Focus outline 4.72:1 on white, 5.32:1 on blue. |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | No sideways overflow on 13 views at 640 px wide or with the text-spacing overrides. |
| 1.4.10 Reflow | pass | No page overflow at 320 px; the compare table scrolls in its own box and holds focusable links. |
| 1.4.3 Contrast (minimum) | pass | Undetermined axe items measured by colour. |
| 2.4.4 Link purpose | pass | Link text names its destination. |
| 2.4.6 Headings and labels | pass | Descriptive. |
| 3.1.1 Language of page | pass | lang="en". |
| 2.1.1 Keyboard | pass | Only native links, buttons, selects, inputs and details. |
| 2.1.2 No keyboard trap | pass | No custom widgets or modals. |
| 2.4.1 Bypass blocks | pass | Skip link, main and nav. |
| 2.4.3 Focus order | pass | Focus stays by the change after Show 50 more and removing a fill-up (tested). |
| 2.4.7 Focus visible | pass | Outline shows on focus (its colour is the 1.4.11 item). |
| 2.4.11 Focus not obscured | pass | No focused control under the compare bar at 1000 px or 320 px (tested). |
| 2.5.8 Target size | pass | axe target-size passes on 13 views. |
| 1.4.13 Content on hover or focus | n/a | No tooltips or popups. |
| 2.2.2 Pause, stop, hide | n/a | Nothing moves. |
| 3.2.2 On input | pass | Nothing navigates on a select change (tested on Compare). |
| 3.3.2 Labels or instructions | pass | Every field has a visible label. |
| 4.1.2 Name, role, value | pass | Native controls; compare buttons carry one label with the vehicle name. |
| 4.1.3 Status messages | pass | One role=status line reports counts and cost updates. |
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

## Fixed since the last run

- `A-0ca2d1` Links must be distinguishable without relying on color
- `A-0e45a9` All touch targets must be 24px large, or leave sufficient space
- `A-15d5a2` Saving your fuel numbers is silent on a vehicle page, and results lists are announced in full elsewhere
- `A-165121` The orange focus outline is too faint
- `A-1a2b78` All touch targets must be 24px large, or leave sufficient space
- `A-203283` Links must be distinguishable without relying on color
- `A-2234c3` Links must be distinguishable without relying on color
- `A-2ff3e4` Choosing a model on the Compare page reloads the page by itself
- `A-3705d2` All touch targets must be 24px large, or leave sufficient space
- `A-5400a6` The sticky compare bar hides focused controls
- `A-54402f` Links must be distinguishable without relying on color
- `A-5a8b38` Links must be distinguishable without relying on color
- `A-6aa2a5` All touch targets must be 24px large, or leave sufficient space
- `A-6fe8c0` Links must be distinguishable without relying on color
- `A-81408e` Links must be distinguishable without relying on color
- `A-a6b7df` Links must be distinguishable without relying on color
- `A-ae04ae` "Add to compare" buttons say both a new label and "pressed", and lose the vehicle name after a click
- `A-b10bb2` Links must be distinguishable without relying on color
- `A-b28a85` Links must be distinguishable without relying on color
- `A-bb87f3` Links must be distinguishable without relying on color
- `A-d7730b` Links must be distinguishable without relying on color
- `A-e0d7a4` Links must be distinguishable without relying on color
- `A-f77be8` Keyboard focus jumps to the top after "Show 50 more" and after removing a fill-up
- `S-5a73f4` The build does not check the guide links it harvested

## Advisory (21)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `V-9ecab6` | validity | Multiple imports on one line | `build.py:3` |  | Split imports |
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

<!-- explorer-checks:state {"passing": true, "date": "2026-12-28", "commit": "36081f822bed65afe6cc2dca6afd43b1d08f1d6a", "open": [], "titles": {}} -->
