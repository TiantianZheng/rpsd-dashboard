# RPSD Review Dashboard

A Streamlit dashboard for exploring reviews of **Reproductive Partners Fertility Center – San Diego (RPSD)**. It displays sentiment and severity results already provided in the input CSV; it does not run analysis models.

## Features

- Average rating, review count, positive sentiment share, and High severity count.
- Sentiment trends, severity distribution, and topic summaries.
- Date, source, sentiment, severity, and additional review filters.
- Individual record cards, table view, and filtered CSV export.
- English date controls: click **Apply date range** after selecting dates.

## Run locally

Use Python **3.12 or 3.13**. Open a terminal in the folder containing `app.py`.

```bash
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

Install dependencies and start the dashboard:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

Open [http://127.0.0.1:8502](http://127.0.0.1:8502). Keep the terminal open; press **Control+C** to stop. This address works only on the computer running the application.

## Data

The application loads **`data/reviews.csv`**. The bundled dataset contains **399 Google and Yelp review records**.

Required columns:

```text
review_id, review_date, source, rating,
sentiment_label, sentiment_score, severity_level, severity_score
```

Dates should use `YYYY-MM-DD`. Optional fields include confidence, severity basis, subtopics, topic flags, owner reply, and duplicate indicators.

- Sentiment categories are **Positive, Neutral, and Negative**.
- Severity levels are **None, Mild, Moderate, and High**.
- Missing or unrecognized labels display as **Unclassified**. None severity is a valid label, not a missing value.
- Positive sentiment share excludes Unclassified records; sentiment trend percentages include them.
- Scores are used directly from the CSV. Averages exclude missing values, and classifications are not inferred from ratings.
- Topic counts use the `topic_*` flags. A review can belong to multiple topics.

The supplied CSV does **not** contain original review text. Cards display record metadata and analysis, with severity explanations labeled **Classification basis**.

To update the input, replace `data/reviews.csv`, rerun the application, and check the results. Filters reset when changed data is loaded.

## Project structure

| File / folder | Purpose |
| --- | --- |
| `app.py` | Dashboard interface and charts |
| `analytics.py` | Loading, filtering, and metrics |
| `date_controls.py` | English date selection |
| `styles.css` | Layout and styling |
| `data/`, `assets/` | Review CSV and clinic logos |
| `.streamlit/config.toml` | Streamlit configuration |
| `requirements.txt` | Python dependencies |
| `test_analytics.py`, `test_app.py` | Data and interface tests |

## Group repository and deployment

For a larger group repository, place this project in **`dashboard/`** and submit it through a feature branch and pull request. Include the Python files, data, assets, and configuration. Do not copy an existing `.git/`, `.venv/`, or `__pycache__/` directory.

On Streamlit Community Cloud, set the entrypoint to **`app.py`**, or **`dashboard/app.py`** for a subfolder. Keep `requirements.txt` beside the entrypoint and merge the theme settings into the repository-root `.streamlit/config.toml`.

Share the deployed **`.streamlit.app`** URL with teammates. See the [deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).

## Tests

From the folder containing `app.py`:

```bash
python -m unittest -v test_analytics.py test_app.py
```

Tests cover metrics, filters, missing values, exports, record views, and date selection. Some assertions depend on the bundled dataset; review them when replacing the CSV.
