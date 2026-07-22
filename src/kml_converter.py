import json
import simplekml


def geojson_to_kml(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as f:
        geojson = json.load(f)

    kml = simplekml.Kml()

    for feature in geojson["features"]:
        geometry = feature["geometry"]

        if geometry["type"] == "Polygon":
            outer = geometry["coordinates"][0]
            kml.newpolygon(
                name="30分圏",
                outerboundaryis=outer
            )

    kml.save(output_file)