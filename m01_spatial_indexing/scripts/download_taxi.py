import io
import os
import time
from pathlib import Path

import pandas as pd
import requests

base_url = "https://data.cityofnewyork.us/resource/2yzn-sicd.csv"

# the Jan 6 till an 12
hours = pd.date_range("2015-01-06", "2015-01-13", freq="h", inclusive="left")

repo_root = Path(__file__).resolve().parents[2]
out_dir = repo_root / "data" / "raw" / "nyc_taxi"
out_dir.mkdir(parents=True, exist_ok=True)

key_id = os.environ["SOCRATA_APP_ID"].strip()
key_secret = os.environ["SOCRATA_APP_TOKEN"].strip()
auth = (key_id, key_secret)

select_cols = ",".join([
    "pickup_datetime",
    "dropoff_datetime",
    "passenger_count",
    "trip_distance",
    "pickup_longitude",
    "pickup_latitude",
    "fare_amount",
])

max_retries = 5
fatal_statuses = {400, 401, 403}

for cur in hours:
    next_hour = cur + pd.Timedelta(hours=1)
    file_path = out_dir / f"{cur:%Y-%m-%dT%H}.csv"
    if file_path.exists():
        continue

    where_clause = (
        f"pickup_datetime >= '{cur:%Y-%m-%dT%H:%M:%S}' "
        f"AND pickup_datetime < '{next_hour:%Y-%m-%dT%H:%M:%S}'"
    )

    content = None
    for attempt in range(max_retries):
        try:
            r = requests.get(
                base_url,
                params={"$where": where_clause, "$limit": 50000, "$select": select_cols},
                auth=auth,
                timeout=120,
            )
            if r.status_code == 200:
                content = r.content
                break
            if r.status_code in fatal_statuses:
                print(f"[{cur:%Y-%m-%dT%H}] Клиентская/auth ошибка HTTP {r.status_code}, повтор не имеет смысла.")
                break
            wait_sec = 2 ** attempt
            print(f"[{cur:%Y-%m-%dT%H}] HTTP {r.status_code}, retry in {wait_sec}с...")
            time.sleep(wait_sec)
        except requests.RequestException as exc:
            wait_sec = 2 ** attempt
            print(f"[{cur:%Y-%m-%dT%H}] Connection error ({exc}), retry in {wait_sec}с...")
            time.sleep(wait_sec)

    if content is None:
        print(f"[{cur:%Y-%m-%dT%H}] Cannot fetch data, file not saved.")
        continue

    data_rows = sum(1 for _ in io.BytesIO(content)) - 1
    if data_rows >= 50000:
        print(f"Warning: {file_path} has {data_rows} data rows. There may be more data for this hour.")

    file_path.write_bytes(content)