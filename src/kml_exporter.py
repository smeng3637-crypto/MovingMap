import simplekml
from pathlib import Path


def export_places_kml(features, filename, layer_name):

    kml = simplekml.Kml(name=layer_name)

    for feature in features:

        p = feature["properties"]

        lon, lat = feature["geometry"]["coordinates"]

        point = kml.newpoint()

        point.name = p.get("name", "名称なし")

        point.description = p.get("formatted", "")

        point.coords = [(lon, lat)]

    Path(filename).parent.mkdir(exist_ok=True)

    kml.save(filename)