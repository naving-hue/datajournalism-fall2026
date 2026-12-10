# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["pandas", "datawrapper"]
# ///

"""Create and publish D.C. Council bill charts with the Datawrapper API."""

from __future__ import annotations

import argparse
import getpass
import json
import os
from pathlib import Path

import pandas as pd


SCRIPT_FOLDER = Path(__file__).resolve().parent
CSV_PATH = SCRIPT_FOLDER / "bill_categories_sample.csv"
CHART_IDS_PATH = SCRIPT_FOLDER / "assignment6_chart_ids.json"

SOURCE_NAME = "D.C. Council"
SOURCE_URL = "https://dccouncil.gov/legislation/"
BYLINE = "Navin Gilchrist"

STATUS_ORDER = [
    "New",
    "Under Council Review",
    "Enacted",
    "Under Congressional Review",
    "Official Law",
]
CATEGORIES = ["Housing", "Education", "Business"]

CHART_COPY = {
    "Housing": {
        "title": "Housing-Related Bills separated by Legislative Status",
        "description": (
            "This chart shows the number of D.C. Council bills, based on a sample, "
            "tagged as housing-related and grouped by their documented legislative status."
        ),
    },
    "Education": {
        "title": "Education-Related Bills by Legislative Status",
        "description": (
            "This chart shows the number of D.C. Council bills, based on a sample, "
            "which are education-related and grouped by their listed legislative status."
        ),
    },
    "Business": {
        "title": "Business-Related Bills Differentiated by Legislative Status",
        "description": (
            "This chart shows the number of D.C. Council bills, based on a sample, "
            "tagged as business-related and organized by their legislative status."
        ),
    },
}
NOTE = (
    "<em>Categories may overlap so bills may appear in more than one chart. "
    "Bills that are withdrawn have been excluded.</em>"
)


def load_bills() -> pd.DataFrame:
    """Read and validate the supplied CSV beside this script."""
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Could not find {CSV_PATH.name}. Put the supplied CSV in the same "
            "folder as assignment6.py."
        )

    bills = pd.read_csv(CSV_PATH)
    required_columns = {"Status", *CATEGORIES}
    missing_columns = required_columns - set(bills.columns)
    if missing_columns:
        raise ValueError(
            "The CSV is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    for category in CATEGORIES:
        normalized = bills[category].astype(str).str.strip().str.lower()
        flags = normalized.map({"true": True, "false": False})
        if flags.isna().any():
            bad_values = sorted(normalized[flags.isna()].unique())
            raise ValueError(f"Unexpected values in {category}: {bad_values}")
        bills[category] = flags

    return bills


def counts_for_category(bills: pd.DataFrame, category: str) -> pd.DataFrame:
    """Count flagged bills in the required status order, excluding withdrawn."""
    status = bills["Status"].astype(str).str.strip()
    active_bills = bills.loc[status != "Withdrawn"]
    observed_statuses = set(active_bills["Status"].dropna().astype(str).str.strip())
    unexpected_statuses = observed_statuses - set(STATUS_ORDER)
    if unexpected_statuses:
        raise ValueError(
            "The CSV contains statuses not listed in the assignment: "
            + ", ".join(sorted(unexpected_statuses))
        )

    counts = (
        active_bills.loc[active_bills[category], "Status"]
        .astype(str)
        .str.strip()
        .value_counts()
        .reindex(STATUS_ORDER, fill_value=0)
    )
    return pd.DataFrame({"Status": STATUS_ORDER, "Bills": counts.to_list()})


def get_datawrapper_module():
    """Prompt for a token if needed, then load the API library."""
    token = os.environ.get("DATAWRAPPER_ACCESS_TOKEN", "").strip()
    if not token:
        token = getpass.getpass("Enter your Datawrapper API token: ").strip()
    if not token:
        raise ValueError("An API token is required to create Datawrapper charts.")

    # The library reads this variable when it is imported. Set it before import
    # so both new charts and saved-chart updates use the prompted token.
    os.environ["DATAWRAPPER_ACCESS_TOKEN"] = token
    import datawrapper as dw

    return dw


def load_chart_ids() -> dict[str, str]:
    """Read saved chart IDs so later runs update instead of duplicate charts."""
    if not CHART_IDS_PATH.exists():
        return {}
    try:
        chart_ids = json.loads(CHART_IDS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Could not read {CHART_IDS_PATH.name}: {exc}") from exc
    if not isinstance(chart_ids, dict):
        raise ValueError(f"{CHART_IDS_PATH.name} must contain a JSON object.")
    return chart_ids


def save_chart_ids(chart_ids: dict[str, str]) -> None:
    CHART_IDS_PATH.write_text(
        json.dumps(chart_ids, indent=2) + "\n", encoding="utf-8"
    )


def set_chart_details(chart, category: str, chart_data: pd.DataFrame) -> None:
    """Apply the submitted design and data to a Datawrapper bar chart."""
    copy = CHART_COPY[category]
    chart.title = copy["title"]
    chart.intro = copy["description"]
    chart.notes = NOTE
    chart.source_name = SOURCE_NAME
    chart.source_url = SOURCE_URL
    chart.byline = BYLINE
    chart.data = chart_data
    chart.label_column = "Status"
    chart.bar_column = "Bills"
    chart.sort_bars = False  # Preserve the assignment's status sequence.
    chart.show_value_labels = True
    chart.base_color = "#2878A5"


def create_update_and_publish(bills: pd.DataFrame) -> None:
    """Create or update all three charts, then publish them via the API."""
    dw = get_datawrapper_module()
    chart_ids = load_chart_ids()

    for category in CATEGORIES:
        chart_data = counts_for_category(bills, category)
        chart_id = chart_ids.get(category)

        if chart_id:
            chart = dw.get_chart(chart_id)
            set_chart_details(chart, category, chart_data)
            chart.update()
        else:
            chart = dw.BarChart(
                data=chart_data,
                label_column="Status",
                bar_column="Bills",
                sort_bars=False,
                show_value_labels=True,
                base_color="#2878A5",
            )
            set_chart_details(chart, category, chart_data)
            chart.create()
            chart_ids[category] = chart.chart_id
            save_chart_ids(chart_ids)

        chart.publish()
        print(f"Published {category}: {chart.get_public_url()}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Count sample D.C. Council bills by category and legislative status, "
            "then create or update and publish three Datawrapper charts."
        )
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Show the counts without asking for an API token or creating charts.",
    )
    args = parser.parse_args()

    bills = load_bills()
    print(f"Loaded {len(bills)} bills from {CSV_PATH.name}.\n")
    for category in CATEGORIES:
        chart_data = counts_for_category(bills, category)
        print(f"{category} bills by legislative status:")
        print(chart_data.to_string(index=False))
        print()

    if not args.preview:
        create_update_and_publish(bills)


if __name__ == "__main__":
    main()
  
