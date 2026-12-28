# Junior mining research: sourced company profiles

![Cover](docs/cover.png)

Independent research on 26 junior mining companies presenting at the **Metals Investor Forum** (Vancouver, January 22–23, 2027). Each company gets a one-page profile built only from what the company has filed or published, with a source and a date next to every figure.

**Read it on the website:** [Home](https://juniorminingresearch.ca/) · [All companies](https://juniorminingresearch.ca/all-companies/) · [Industry news](https://juniorminingresearch.ca/industry-news/) · [Companies](https://juniorminingresearch.ca/mif-2027/) · [Compare companies](https://juniorminingresearch.ca/mif-2027/explorer/) · [Catalyst calendar](https://juniorminingresearch.ca/calendar/) · [Methodology](https://juniorminingresearch.ca/methodology/) · [Corrections](https://juniorminingresearch.ca/corrections/)

By [Víctor González, FMVA](https://www.linkedin.com/in/victorgmondragon/) · Vancouver. Personal research, not investment advice.

## What's in this repository

| Folder | Contents |
|---|---|
| `facts/<code>/` | The data behind each profile, as CSV files: key numbers, study facts, milestones, questions for management and sources. Every figure has a source and a date. |
| `web_page.py` | Builds the website page for a company from its facts folder. |
| `tools/check_facts.py` | Checks that every figure has a dated source; runs automatically on every change. |
| `docs/DATA_DICTIONARY.md` | What each file and column means. |
| `docs/project_locations.csv` | Project coordinates, with the document each comes from. |
| `docs/catalysts.csv`, `docs/catalysts.ics` | Company-announced upcoming events; the .ics file can be added to Google, Apple or Outlook calendars. |
| `tools/calendar.py` | Builds the catalyst calendar from each company's `next.csv`. |
| `CHANGELOG.md` | Every published change, newest first. |

Changes are listed in [CHANGELOG.md](CHANGELOG.md), and each commit names the source behind a correction. Dated snapshots are published as [Releases](https://github.com/Victorgm-ai/mining-research/releases).

## How to cite

Junior Mining Research (2026). *Metals Investor Forum 2027: sourced company profiles*, release v2026.12. https://github.com/Victorgm-ai/mining-research

## The standard

- **Every material figure has a source and a date.** Labels:
  - NOT VERIFIED: could not be confirmed in a primary source.
  - ESTIMATE / "my arithmetic": a number I calculated myself.
- **Primary sources first:** company releases, NI 43-101 technical reports, MD&A and SEC/SEDAR+ filings. Sponsored articles are labelled, or not used for figures.
- **Checked before publishing:** every claim is checked against the original document, and I review anything published.
- **Market cap, never EV.** No price targets, ratings or valuations.
- **Plans are not results:** a term sheet is not a closed deal, drilled width is not true width, and Indicated and Inferred resources are kept separate.
- **Disclosure:** I hold no shares of the companies profiled here.

## Coverage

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

## What's next

- More companies from other events, including US juniors.
- 3D district maps of the covered projects (Toodoggone and Bridge River in BC first). Locations come from BC government assessment reports.
- Generating the website and PDFs directly from these facts files, so a correction only needs to be made once.

## License

Code: MIT. The research text and data are © Víctor González. You may quote them with attribution and a link.
