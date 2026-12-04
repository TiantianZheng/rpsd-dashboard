# RPSD Review Dashboard

A Streamlit application for exploring reviews of **Reproductive Partners Fertility Center – San Diego (RPSD)**. It combines rating summaries, sentiment trends, severity classifications, topic summaries, and individual review analysis in one Reviews page.

**Implementation status:** the dashboard is implemented and runs against the provided, analyzed review dataset. It does not train or call a sentiment model, assign severity levels, scrape reviews, or generate synthetic analysis. Sentiment and severity outputs are supplied by the upstream analysis pipeline and read directly from the CSV.

## Contents

- [Quick start](#quick-start)
- [Using the dashboard](#using-the-dashboard)
- [Data input and schema](#data-input-and-schema)
- [Metric definitions](#metric-definitions)
- [Current dataset snapshot](#current-dataset-snapshot)
- [Updating the review data](#updating-the-review-data)
- [Project structure](#project-structure)
- [Adding this project to the group repository](#adding-this-project-to-the-group-repository)
- [Deployment and sharing](#deployment-and-sharing)
- [Tests](#tests)
- [Troubleshooting](#troubleshooting)
- [Current limitations](#current-limitations)

## Quick start

### Requirements

- Python **3.12 or 3.13** is recommended.
- `pip` and the ability to create a Python virtual environment.
- All project files, including `assets/`, `data/`, and the hidden `.streamlit/` directory.

The application has been tested with Python **3.13.9**, Streamlit **1.66.1**, pandas **2.3.3**, and Plotly **6.9.0**. The supported dependency ranges are declared in `requirements.txt`; dependencies are not pinned to an exact lockfile.

No API key, database connection, model download, or external account is required to run the application locally. Installing dependencies requires internet access.

### macOS / Linux

Open a terminal in the directory containing `app.py`, then run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

### Windows PowerShell

From the directory containing `app.py`:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

Open **[http://127.0.0.1:8502](http://127.0.0.1:8502)** in a browser. Keep the terminal running while using the dashboard; press **Control+C** to stop the server.

`127.0.0.1` is a local address. Sending this address to another person does not give them access to your running application. See [Deployment and sharing](#deployment-and-sharing) for a shared online URL.

The macOS `start.command` file is an optional convenience launcher. The explicit commands above are the recommended setup instructions for a new team member.

## Using the dashboard

All metrics, charts, topic counts, records, and exports reflect the active filters.

| Area | Functionality |
| --- | --- |
| Date range | Choose English-labeled start and end dates, then select **Apply date range**. **All dates** restores the complete available period. |
| Main filters | Search records and filter by source, sentiment, or severity. |
| More | Filter by topic, owner reply, the existing `insurance_period` tag, or exclude flagged duplicate texts. |
| Summary cards | View average rating, total reviews, positive sentiment share, and High severity count. |
| Sentiment trends | Choose monthly, quarterly, or yearly buckets and display review counts, sentiment shares, or average sentiment scores. |
| Severity distribution | View the distribution of supplied severity labels and the average severity score. |
| Review topics | Compare topic mentions and their associated Negative and High severity counts. |
| Cards | Browse six records per page, newest first, with source, date, rating, classifications, scores, and classification basis. |
| Analysis details | Expand a card to view its full review ID, confidence, owner reply, classification method, topic list, and duplicate flag. |
| Table | Inspect the filtered records in a sortable table. |
| Export filtered reviews | Download the filtered records as a CSV. |
| Reset | Restore the default filters and full reporting period. |

The interface uses English labels throughout. Date selection uses explicitly defined English month names rather than a browser-localized calendar. Changing draft dates does not affect the dashboard until **Apply date range** is selected. An invalid range cannot be applied.

Search is case-insensitive and treats the query as literal text, not a regular expression. It searches review IDs, subtopics, severity bases, and review text if a future input file supplies it.

**Record content:** the current input does not contain original review text. A card's **Classification basis** is the supplied explanation for its severity classification, not a quotation from the review.

## Data input and schema

The application loads:

```text
data/reviews.csv
```

The original handoff file was named `rpsd_review_data_dashboard.csv`; a copy is included under the stable application filename above. The path is resolved relative to `app.py`, so teammates do not need the original author's local file paths.

Files must be CSV encoded as UTF-8 or UTF-8 with a byte-order mark. Each row represents one review record.

### Required columns

All eight column names below must exist. Individual analysis cells may be blank; a missing column is different from a blank value.

| Column | Expected content | Dashboard behavior |
| --- | --- | --- |
| `review_id` | Review identifier; unique values are recommended | Used for record identification, ordering, search, and export. |
| `review_date` | Review date; `YYYY-MM-DD` is recommended | Determines reporting limits and time buckets. Unparseable dates are excluded with a warning. |
| `source` | Review platform, such as `google` or `yelp` | Displayed in title case and used as a source filter. |
| `rating` | Numeric star rating; the current data uses 1–5 | Used for average rating and record display. |
| `sentiment_label` | `positive`, `neutral`, `negative`, or blank | Used for sentiment categories and counts. Blank or unrecognized labels display as **Unclassified**. |
| `sentiment_score` | Numeric upstream sentiment score, or blank | Used directly for average-score trends and record details. |
| `severity_level` | `none`, `mild`, `moderate`, `high`, or blank | Used directly for severity categories and filters. Blank or unrecognized labels display as **Unclassified**. |
| `severity_score` | Numeric upstream severity score, or blank | Displayed directly and averaged over nonmissing values. |

The dashboard does not define the models' score scales, formulas, or classification thresholds. Those definitions belong to the upstream analysis pipeline. Updating a rating does not automatically change sentiment or severity.

### Optional fields used by the interface

| Column | Purpose |
| --- | --- |
| `clinic` | Retained as source metadata; the current application is for RPSD rather than a multi-clinic comparison. |
| `confidence_score` | Sentiment confidence shown in expanded details; expected as a fraction for percentage display. |
| `owner_replied` | `1` = Replied, `0` = Not replied, blank or unrecognized = Unknown. |
| `insurance_period` | Existing source tag offered as a filter; the dashboard does not derive this field from dates. |
| `severity_basis` | Classification explanation shown on cards and included in search. |
| `severity_classification_method` | Classification method shown in expanded details. |
| `subtopics` | Human-readable topic list. The current data separates topics with ` | `. |
| `duplicate_review_text` | `1` flags a potential duplicate text. Such records are included unless explicitly excluded. |
| `review_text` or `text` | If supplied in a future dataset, the original text is shown in expanded card details and becomes searchable. |

### Multi-label topic flags

Topic summaries and topic filtering use the following binary flags. `1` indicates that a review belongs to the topic.

| Input column | Display label |
| --- | --- |
| `topic_billing_finance` | Billing & finance |
| `topic_clinical_coordinators` | Clinical coordinators |
| `topic_clinical_physician_front_desk` | Physician / front desk |
| `topic_lab_embryology` | Lab / embryology |
| `topic_other` | Other |
| `topic_wholistic` | Wholistic |

If these flags are missing, their topic counts are zero. The dashboard does not infer flags from the `subtopics` string. **Wholistic** preserves the existing source taxonomy.

The current file also contains `review_month`, `collection_method`, `has_text`, `prob_positive`, `prob_neutral`, `prob_negative`, `was_truncated`, and `subtopic_count`. These fields are retained for export but do not independently determine dashboard classifications or topic counts.

## Metric definitions

| Metric | Calculation |
| --- | --- |
| Total reviews | Number of rows remaining after all active filters. |
| Average rating | Arithmetic mean of nonmissing numeric `rating` values in the filtered records. |
| Positive sentiment share | Positive-labeled reviews divided by all recognized sentiment-labeled reviews: Positive + Neutral + Negative. Unclassified records are excluded from this denominator. |
| High severity | Number of filtered rows whose existing `severity_level` is High. |
| Sentiment trend: count | Number of reviews in each time bucket and sentiment category, including Unclassified. |
| Sentiment trend: share | Category count divided by **all** filtered reviews in the same time bucket, including Unclassified. |
| Sentiment trend: average score | Mean of nonmissing `sentiment_score` values in each time bucket. |
| Severity distribution | Review counts for None, Mild, Moderate, High, and Unclassified. The donut total includes all filtered rows. |
| Average severity score | Mean of nonmissing `severity_score` values in the filtered records. |
| Topic mentions | Number of filtered reviews with the corresponding topic flag set to `1`. |
| Topic Negative / High severity | Number of reviews within that topic that have the respective existing sentiment or severity label. |
| Sentiment analysis coverage | Recognized sentiment-labeled reviews divided by all filtered reviews. |

Additional rules:

- The start and end dates are **inclusive**.
- **None severity** means an existing `none` label; it does not mean an analysis result is missing.
- Numeric conversion failures become missing values. Missing scores are not replaced by zero.
- Time buckets without observations have no average score or percentage. Count charts can show zero-count periods.
- Topic membership is multi-label. One review may count toward multiple topics, so topic totals can exceed the review count.
- Ratings, sentiment labels, and severity levels are independent inputs. The dashboard preserves records with apparently conflicting outputs for the team to inspect.
- Duplicate text flags do not remove records automatically. Repeated review IDs are not automatically merged or deduplicated either.
- An empty filter result shows a clear empty state rather than stale charts.
- Exports retain original column names and source label values, including missing labels. Display capitalization and internal helper columns are not substituted into the exported schema. Numeric formatting may change after parsing.

## Current dataset snapshot

These values describe the **bundled handoff dataset**, not every future CSV. The initial view includes all available records.

| Check | Value |
| --- | --- |
| Reviews | 399 |
| Review dates | February 12, 2009 – October 28, 2026 |
| Sources | Google: 224; Yelp: 175 |
| Average rating | 4.38 / 5 |
| Sentiment | Positive: 286; Neutral: 34; Negative: 50; Unclassified: 29 |
| Severity | None: 298; Mild: 9; Moderate: 44; High: 19; Unclassified: 29 |
| Positive sentiment share | 286 / 370 = 77.3% |
| Sentiment analysis coverage | 370 / 399 = 92.7% |
| Flagged duplicate texts | 20; excluding them leaves 379 records |
| Owner reply | Replied: 258; Not replied: 23; Unknown: 118 |

A positive sentiment percentage can differ from the percentage of high star ratings because the categories come from separate input fields.

## Updating the review data

1. Export the updated review analysis to CSV using the same required column names.
2. Replace `data/reviews.csv`. Keep its filename and location unchanged.
3. Check that dates, numeric scores, labels, and topic flags follow the schema above.
4. Run the application and verify the reporting limits, record count, missing classifications, and sample record details.
5. Run the tests. Some tests deliberately assert the bundled snapshot's counts; when the dataset changes, review and update those expectations in **both** `test_analytics.py` and `test_app.py`.
6. Commit the reviewed data and any corresponding test updates through the team's normal pull-request process.

The loader caches results by file contents. When a changed file is loaded, the dashboard resets filters and draft dates to the new dataset's defaults. If the running application does not detect the file change, rerun the page or restart the server.

## Project structure

```text
project-root/
├── app.py                    # Page layout, charts, record cards, and export controls
├── analytics.py              # CSV parsing, validation, filtering, and aggregation
├── date_controls.py          # English-only date selection and range validation
├── styles.css                # Dark canvas, light cards, typography, and responsive layout
├── requirements.txt          # Python dependency ranges
├── start.command             # Optional macOS launcher
├── test_analytics.py         # Data and metric tests
├── test_app.py               # Streamlit interaction tests
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml           # Streamlit theme and server settings
├── assets/
│   ├── rpsd-logo.png         # Supplied clinic logo with wordmark
│   └── rpsd-symbol.jpeg      # Supplied symbol, also used as the page icon
└── data/
    └── reviews.csv          # Analyzed review records consumed by the application
```

## Adding this project to the group repository

If the group repository contains other project tracks, place this application in a dedicated **`dashboard/`** directory. Keep this README inside that directory so it does not replace the group's top-level README.

Copy the application files and folders, including `assets/`, `data/`, and `.streamlit/`. **Do not copy an existing `.git/` directory, `.venv/`, `__pycache__/`, local secrets, or a ZIP archive into the group repository.** The group's repository must retain its own Git history.

A typical contribution workflow is:

```bash
# Replace both placeholders with the group's actual URL and clone directory.
git clone <TEAM_REPOSITORY_URL>
cd <TEAM_REPOSITORY_DIRECTORY>
git switch -c feature/review-dashboard
```

Copy the project into `dashboard/`, then review the added files:

```bash
git add dashboard/
git diff --cached --stat
git commit -m "Add RPSD review dashboard"
git push -u origin feature/review-dashboard
```

Open a pull request into the team's target branch and follow the group's review process. The commands above are an example for a new clone; they do not require changing the remote of an existing personal checkout.

For a repository that contains only this dashboard, the application files can instead live directly at the repository root.

## Deployment and sharing

### Application at the repository root

1. Include `app.py`, `analytics.py`, `date_controls.py`, `styles.css`, `requirements.txt`, `assets/`, `data/`, and `.streamlit/config.toml` in the repository.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) and connect the repository.
3. Create an app, select the intended branch, and set **Main file path** to `app.py`.
4. Deploy and share the generated `.streamlit.app` URL.

### Application inside `dashboard/`

Use **Main file path** `dashboard/app.py`. Keep `dashboard/requirements.txt` beside the entrypoint, or merge its dependencies into an existing root requirements file after checking compatibility.

Community Cloud runs from the repository root. Put the shared Streamlit configuration at **`<repository-root>/.streamlit/config.toml`**; if the team already has this file, merge the required settings rather than overwriting it. The provided application resolves data, CSS, and logo paths relative to its own entrypoint.

For a local run that mirrors this layout, run from the team repository root:

```bash
python -m pip install -r dashboard/requirements.txt
python -m streamlit run dashboard/app.py --server.address 127.0.0.1 --server.port 8502
```

For team-only viewing, configure private application access and invite viewers through the hosting service. The application itself does not implement authentication. Commits to the branch connected to Streamlit Community Cloud update the deployed application.

Official references: [file organization](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization), [deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy), and [sharing](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app).

## Tests

From the directory containing `app.py`:

```bash
python -m unittest -v test_analytics.py test_app.py
```

If the application is in `dashboard/`, run the tests from the team repository root with:

```bash
python -m unittest discover -s dashboard -p "test_*.py" -v
```

The current suite contains **10 tests**:

- Data totals and preservation of supplied scores.
- Missing analysis values and Unclassified labels.
- Date filtering and combined filters.
- Trend counts, shares, empty buckets, and multi-label topic totals.
- Explicit duplicate exclusion and CSV export schema.
- Invalid files and unparseable dates.
- Cards/Table switching, pagination, search, empty results, and filter reset.
- English date controls, draft-versus-applied ranges, leap years, and invalid date order.

The listed items summarize coverage; some individual tests exercise multiple behaviors. Snapshot-specific expectations must be reviewed when the input dataset changes.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| `app.py` or `requirements.txt` cannot be found | Run the commands from the project directory, or use the documented `dashboard/` paths from the team repository root. |
| `ModuleNotFoundError` | Install `requirements.txt` using the same Python environment used to launch Streamlit. |
| Missing logo, stylesheet, or data | Confirm that the corresponding folders were committed, with the exact names shown in the project tree. |
| Cloud reports no `date_controls` module | Include `date_controls.py` beside `app.py`; uploading only the entrypoint is insufficient. |
| Theme differs locally or on Cloud | Check the working directory and the repository-root `.streamlit/config.toml` configuration. |
| Port 8502 is already in use | Open the existing server, stop it with Control+C, or choose another available port. |
| Dates do not update the records | Select **Apply date range**. Draft selections are intentionally not applied immediately. |
| No matching records | Reset the filters or broaden the reporting period. |
| A card says Unclassified | Inspect the corresponding CSV label. Blank and unrecognized analysis labels are not inferred from ratings. |
| Topic counts are unexpectedly zero | Check the relevant `topic_*` flags. A populated `subtopics` string alone does not create flag values. |
| Tests fail after replacing the CSV | Compare the new dataset with the documented snapshot and update reviewed test expectations where appropriate. |
| Teammates cannot open the local URL | Deploy the application; `127.0.0.1` always refers to the viewer's own computer. |

## Current limitations

- Original review text, author names, and review URLs are absent from the supplied dataset. The interface shows record metadata and existing analysis rather than reconstructing them.
- The application is read-only: it has no review editing, model inference, scheduled data collection, database persistence, or alert notification workflow.
- It displays RPSD records only; competitor comparisons and AI visibility rankings are outside this version's scope.
- Severity labels and scores are analysis outputs, not clinical risk probabilities or independently verified findings.
- The loader checks required columns and parseable dates, but does not certify upstream model quality or enforce every possible business rule on numeric values.
- Typography uses local fonts with fallbacks. CSS customization of Streamlit controls should be visually checked after framework upgrades.
