import json
import csv
from pathlib import Path


def save_json(data, filename):
    Path(filename).parent.mkdir(exist_ok=True)

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_places_csv(features, filename):
    Path(filename).parent.mkdir(exist_ok=True)

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:

        writer = csv.writer(f)

        writer.writerow([
            "名前",
            "住所",
            "距離(m)",
            "緯度",
            "経度"
        ])

        for feature in features:

            p = feature["properties"]

            writer.writerow([
                p.get("name", ""),
                p.get("formatted", ""),
                p.get("distance", ""),
                feature["geometry"]["coordinates"][1],
                feature["geometry"]["coordinates"][0]
            ])