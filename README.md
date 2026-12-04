# RPSD Review Dashboard

A single-page Streamlit dashboard built from the provided `rpsd_review_data_dashboard.csv`. It loads a copy of the actual review data from `data/reviews.csv` and displays the existing sentiment and severity analysis without rerunning any models.

## Run locally

The local preview is available at [http://127.0.0.1:8502](http://127.0.0.1:8502) while the server is running.

On macOS, double-click `start.command` in this folder. The launcher first looks for this project's virtual environment, then the previous desktop project's environment at `~/Desktop/clinic-dashboard/.venv`. If neither exists, it creates a local virtual environment and installs the dependencies.

Alternatively, open a terminal in this folder and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

Keep the terminal open while using the dashboard. Press Control+C to stop it. If the dashboard is already running on port 8502, open its existing address instead of starting a second instance. The local server listens only on this computer.

## Share with teammates

The `127.0.0.1` address works only on the computer running the server. To give teammates a shared web address, deploy the application to a hosting service.

For Streamlit Community Cloud:

1. Create a GitHub repository and upload this folder's contents to the repository root, including `app.py`, `analytics.py`, `styles.css`, `requirements.txt`, `assets/`, `data/`, and the hidden `.streamlit/` folder. Upload the extracted files, not the ZIP archive.
2. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) and connect your GitHub account.
3. Select **Create app**, choose the repository and branch, and set **Main file path** to `app.py`.
4. Deploy the application and share the generated `.streamlit.app` address.
5. For access limited to teammates, use a private repository and private app, then invite viewers by email.

See the official [deployment instructions](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) and [sharing instructions](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app).

## Interface and features

The dashboard uses a dark blue canvas, light content cards, larger supporting text, and the supplied RPSD brand assets. The logo is displayed in an inverse treatment through CSS to blend into the header; the original image files are preserved. The title uses Times New Roman with serif fallbacks.

- **Filters:** date range, search, source, sentiment, and severity. The date selector uses explicit English month names and buttons, independent of browser language; draft dates take effect only after **Apply date range** is clicked. The compact **More** menu includes topic, owner reply, the original insurance-period tag, and flagged duplicate texts.
- **Summary cards:** average star rating, review count, positive sentiment share, and High severity count.
- **Sentiment trends:** monthly, quarterly, or yearly review counts, sentiment shares, or average `sentiment_score`.
- **Severity distribution:** a donut chart, category counts, and the average existing `severity_score`.
- **Review topics:** multi-label topic counts, negative review counts, and High severity counts.
- **Review explorer:** Cards and Table views. Cards show six records per page, sorted newest first. Expand **Analysis details** for the full review ID, confidence, reply status, classification method, all topics, and duplicate flag.
- **Export filtered reviews:** download the currently filtered records with the original CSV fields.

The page does not include connection badges, an upload control, or data-management panels. To update the dataset, replace `data/reviews.csv` and rerun the application. Filters reset when the file contents change.

## Data and metric definitions

The bundled file contains **399 records**, dated **2009-02-12 through 2026-10-28**: 224 Google reviews and 175 Yelp reviews. All records are included by default.

- **Existing analysis:** `sentiment_label`, `sentiment_score`, `severity_level`, and `severity_score` are read directly. Sentiment is not inferred from star ratings, and the dashboard does not introduce severity score thresholds.
- **Sentiment labels:** 286 positive, 34 neutral, 50 negative, and 29 missing. Labels are capitalized for display. Missing or unrecognized labels appear as **Unclassified**.
- **Severity labels:** 298 none, 9 mild, 44 moderate, 19 high, and 29 missing. **None** is an existing classification and is distinct from a missing value.
- **Average rating:** 4.38 across the full dataset.
- **Positive sentiment share:** **286 / 370 = 77.3%**. The denominator includes only sentiment-labeled records. In contrast, sentiment trend shares include Unclassified records in each time bucket's denominator.
- **Score averages:** missing numeric values are excluded. Time buckets with no score observations remain gaps rather than being filled with zero. Severity scores are displayed as provided and are not interpreted as clinical risk probabilities.
- **Independent fields:** star ratings, sentiment labels, and severity levels are kept independent. A highly rated record may have a High severity label; the original result is preserved.
- **Topics:** the `topic_*` flags support multiple topics per review. Total topic mentions can exceed the review count. The label **Wholistic** preserves the source taxonomy.
- **Owner replies:** `owner_replied = 1` means Replied, `0` means Not replied, and missing means Unknown.
- **Duplicate flags:** 20 records have `duplicate_review_text` set. They remain included unless explicitly excluded, leaving 379 records. No automatic deletion or merging is performed.
- **Review text:** the provided CSV has no original review text, authors, or review URLs. Cards therefore show review metadata and analysis results, with the classification basis clearly labeled. If a future dataset includes a `review_text` or `text` column, its contents can be displayed in the expanded details.
- **Exports:** original fields and missing labels are preserved. Internal helper columns are excluded. Numeric fields are converted to numeric types.
- **Scope:** the dataset contains only RPSD reviews. No synthetic competitor results or AI rankings are added.

## Validation

In an environment with the dependencies installed, run:

```bash
python -m unittest -v test_analytics.py test_app.py
```

The data tests cover preservation of existing scores, missing classifications, date and combined filters, trend totals and denominators, multi-label topics, duplicate flags, exports, and invalid inputs. Streamlit AppTest covers Cards and Table views, pagination, source and severity filters, empty results, reset behavior, missing-score trends, and date ranges.

## Project files

| File or folder | Purpose |
| --- | --- |
| `app.py` | Streamlit interface and chart rendering |
| `analytics.py` | CSV loading, validation, filtering, and aggregation |
| `date_controls.py` | English-only date selection and range validation |
| `styles.css` | Typography, colors, spacing, and responsive layout |
| `.streamlit/config.toml` | Streamlit theme and server configuration |
| `data/reviews.csv` | Current review dataset |
| `assets/` | Supplied RPSD logo files |
| `requirements.txt` | Python dependencies |
| `start.command` | macOS launcher |
| `test_analytics.py` | Data and metric tests |
| `test_app.py` | Dashboard interaction tests |
