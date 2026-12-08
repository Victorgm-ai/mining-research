# Data dictionary

Each company has a folder `facts/<code>/`, where `<code>` is the ticker in lower case. All files are UTF-8 CSV with a header row.

| File | Columns | What it holds |
|---|---|---|
| `company.csv` | `key`, `value` | One row per field: `name`, `ticker`, `project`, `stage`, `disclosure` and others used on the page. |
| `headline.csv` | `key`, `value`, `label`, `source` | The four key numbers at the top of a profile. `source` names the document and its date; a link may follow after ` \| `. |
| `study.csv` | `item`, `value`, `source` | Detailed facts: resources, studies, financings, operations. Same source rule. |
| `milestones.csv` | `when`, `what` (newer files add `source`, `checked_on`) | Dated events that already happened, or company plans where no `next.csv` exists. |
| `next.csv` | `when`, `window_start`, `window_end`, `catalyst`, `status`, `conditions`, `source`, `source_date`, `checked_on` | Upcoming catalysts the company itself announced. `window_start`/`window_end` are the bounds of the announced window (a quarter, a month), not exact dates; blank when no date was given. |
| `questions.csv` | `question` | Questions for management, each tied to a number in the profile. |
| `sources.csv` | `source` | The full list of documents used. |
| `captions.csv` | `chart`, `caption`, `title`, `unit` | Text and units for the profile's chart. |
| `bars_*.csv` | depends on the chart | The chart data (for example `period`, `oz`). |

## Labels used in values and sources

- **NOT VERIFIED:** could not be confirmed in a primary source.
- **ESTIMATE / "my arithmetic":** calculated by the author from published figures; the inputs are named.
- Dates are written as they appear in the source document (for example "Oct 27 2026").

## Rules checked automatically

`tools/check_facts.py` runs on every change to `facts/` and fails if a figure in `headline.csv` or `study.csv` has no source, or a source with no year.
