import csv
from geocoder import geocode

def load_properties(filename):

    properties = []

    with open(filename, encoding="utf-8-sig") as f:

        reader = csv.DictReader(f)

        for row in reader:

            lon, lat = geocode(row["住所"])

            row["lon"] = lon
            row["lat"] = lat

            properties.append(row)

    return properties