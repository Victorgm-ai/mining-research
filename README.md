# Junior mining research: sourced company profiles

![Junior Mining Research: 67 companies across MIF, VRIC and AME Roundup in Vancouver, January 2027; 26 detailed datasets and 41 website-only profiles](docs/cover.png)

Independent, source-based research on junior mining companies, with conference preparation, company profiles, and tools for comparing projects. The research is free to read and is not investment advice.

By [Víctor González, FMVA](https://www.linkedin.com/in/victorgmondragon/) · Vancouver, Canada.

## January 2027 | Three Vancouver mining events

**67 unique companies covered across three events.** Explore the company profiles and compare companies for each conference:

| Event | Dates (2027) | Companies covered | Explore |
|---|---|---:|---|
| [Metals Investor Forum (MIF)](https://juniorminingresearch.ca/mif-2027/) | January 22–23 | 26 | [Compare companies](https://juniorminingresearch.ca/mif-2027/explorer/) |
| [Vancouver Resource Investment Conference (VRIC)](https://juniorminingresearch.ca/vric-2027/) | January 24–25 | 54 | [Compare companies](https://juniorminingresearch.ca/vric-2027/explorer/) |
| [AME Roundup](https://juniorminingresearch.ca/ame-2027/) | January 25–28 | 9 | [Compare companies](https://juniorminingresearch.ca/ame-2027/explorer/) |
| **Unique companies (after overlap)** | | **67** | [Full coverage directory](docs/EVENT_COVERAGE.md) |

These are the companies included in the research lists, not complete conference rosters or confirmation of attendance. Some companies appear in more than one event. The [coverage directory](docs/EVENT_COVERAGE.md) includes each company's ticker, event affiliations, profile link, website modification date and public data availability (snapshot: December 28, 2026).

## Where to read the research

- **Website:** [Junior Mining Research](https://juniorminingresearch.ca/) · [All companies](https://juniorminingresearch.ca/all-companies/) · [Industry news](https://juniorminingresearch.ca/industry-news/) · [Catalyst calendar](https://juniorminingresearch.ca/calendar/) · [Methodology](https://juniorminingresearch.ca/methodology/) · [Corrections](https://juniorminingresearch.ca/corrections/)
- **Public GitHub repository:** [Detailed CSV facts for 26 MIF companies](facts/) and a [directory with links to all 67 event-covered companies](docs/EVENT_COVERAGE.md). The other 41 companies have website profiles only; their detailed datasets are not part of this repository.

## What's in this repository

| Folder | Contents |
|---|---|
| [`docs/EVENT_COVERAGE.md`](docs/EVENT_COVERAGE.md) | Directory of 67 event-covered companies, with tickers, profile links, website modification dates, and public dataset availability. |
| `facts/<code>/` | The data behind each of the 26 MIF profiles, as CSV files: key numbers, study facts, milestones, questions for management and sources. Every figure has a source and a date. |
| `web_page.py` | Builds the website page for a company from its facts folder. |
| `tools/check_facts.py` | Checks that every figure has a dated source; runs automatically when facts or the checker change. |
| `docs/DATA_DICTIONARY.md` | What each file and column means. |
| `docs/project_locations.csv` | Project coordinates, with the document each comes from. |
| `docs/catalysts.csv`, `docs/catalysts.ics` | Company-announced upcoming events; the .ics file can be added to Google, Apple or Outlook calendars. |
| `tools/calendar.py` | Builds the catalyst calendar from each company's `next.csv`. |
| `CHANGELOG.md` | Every published change, newest first. |

Changes are listed in [CHANGELOG.md](CHANGELOG.md), and each commit names the source behind a correction. Dated snapshots are published as [Releases](https://github.com/Victorgm-ai/mining-research/releases).

## How to cite

- Detailed datasets: Junior Mining Research (2026). *Metals Investor Forum 2027: sourced company profiles*, release v2026.12. https://github.com/Victorgm-ai/mining-research
- Event directory: Junior Mining Research (2026). [*January 2027 event coverage directory*](docs/EVENT_COVERAGE.md), snapshot December 28, 2026.

## The standard

- **Every material figure has a source and a date.** Labels:
  - NOT VERIFIED: could not be confirmed in a primary source.
  - ESTIMATE / "my arithmetic": a number I calculated myself.
- **Primary sources first:** company releases, NI 43-101 technical reports, MD&A and SEC/SEDAR+ filings. Sponsored articles are labelled, or not used for figures.
- **Checked before publishing:** every claim is checked against the original document, and I review anything published.
- **Market cap, never EV.** No price targets, ratings or valuations.
- **Plans are not results:** a term sheet is not a closed deal, drilled width is not true width, and Indicated and Inferred resources are kept separate.
- **Disclosure:** I hold no shares of the companies profiled here.

## Downloadable detailed datasets

The disclosure above applies to the existing 26 detailed profiles in this repository. The broader directory does not extend that disclosure or the scope of the downloadable catalyst feed and project coordinates.

<details>
<summary>View the 26 MIF companies with detailed CSV data</summary>


| Code | Company | Ticker |
|---|---|---|
| ahr | Amarc Resources | TSXV: AHR |
| alx | Alex Metals | TSXV: ALX |
| aumb | 1911 Gold | TSXV: AUMB |
| auoz | Emperor Metals | CSE: AUOZ |
| azm | Azimut Exploration | TSXV: AZM |
| bnkr | Bunker Hill Silver | TSX: BNKR |
| byn | Banyan Gold | TSXV: BYN |
| edg | Endurance Gold | TSXV: EDG |
| epl | Eagle Plains Resources | TSXV: EPL |
| glad | Gladiator Metals | TSXV: GLAD |
| got | Goliath Resources | TSXV: GOT |
| gtc | Getty Copper | TSXV: GTC |
| jugr | Juggernaut Exploration | TSXV: JUGR |
| kdk | Kodiak Copper | TSXV: KDK |
| kfr | Kingfisher Metals | TSXV: KFR |
| mfg | Mayfair Gold | TSXV: MFG |
| nsky | North Sky Metals | TSXV: NSKY |
| pgld | P2 Gold | TSXV: PGLD |
| smn | Sun Summit Minerals | TSXV: SMN |
| soi | Sirios Mining | TSXV: SOI |
| sum | Summit Royalties | TSXV: SUM |
| tau | Thesis Gold & Silver | TSXV: TAU |
| tsk | Talisker Resources | TSX: TSK |
| tuf | Honey Badger Silver | TSXV: TUF |
| wgo | White Gold | TSXV: WGO |
| wrlg | West Red Lake Gold | TSXV: WRLG |

</details>

## What's next

- Maintain the event coverage directory and review future detailed dataset expansions separately.
- 3D district maps of the covered projects (Toodoggone and Bridge River in BC first). Locations come from BC government assessment reports.
- Generating the website and PDFs directly from these facts files, so a correction only needs to be made once.

## License

Code: MIT. The research text and data are © Víctor González. You may quote them with attribution and a link.
