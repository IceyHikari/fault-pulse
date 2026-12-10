# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///

"""
Fetch the numbers once, save the raw reply to data/, and never fetch again.

    uv run fetch.py

The USGS feed is fetched once so that the artwork is based on a fixed thirty-day
snapshot and can be regenerated without internet access.
"""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import requests

URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson"
FILE = "usgs-earthquakes-past-30-days.geojson"
HERE = Path(__file__).parent
DATA = HERE / "data"


def fetch(url, path):
    """Ask for the file once. If it is already in data/, do nothing."""
    if path.exists():
        print(f"data/{path.name} is already here ({path.stat().st_size // 1024} KB). "
              "Delete it to fetch again.")
        return path
    print(f"asking {url}")
    reply = requests.get(url, timeout=60, headers={"User-Agent": "SD5913 PolyU student"})
    reply.raise_for_status()
    payload = reply.content
    try:
        snapshot = json.loads(payload)
    except ValueError as error:
        raise ValueError("USGS response is not valid JSON; no snapshot was saved") from error
    if (
        not isinstance(snapshot, dict)
        or snapshot.get("type") != "FeatureCollection"
        or not isinstance(snapshot.get("features"), list)
    ):
        raise ValueError("USGS response is not a GeoJSON FeatureCollection; no snapshot was saved")

    path.parent.mkdir(parents=True, exist_ok=True)
    # Publish the completed raw reply without replacing another downloader's file.
    with NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as pending:
        staged = Path(pending.name)
        try:
            pending.write(payload)
            pending.close()
            path.hardlink_to(staged)
        except FileExistsError:
            return path
        finally:
            staged.unlink(missing_ok=True)
    print(f"saved data/{path.name} ({path.stat().st_size // 1024} KB). Now: git add data")
    return path


if __name__ == "__main__":
    try:
        fetch(URL, DATA / FILE)
    except (OSError, ValueError, requests.RequestException) as error:
        raise SystemExit(error) from error
