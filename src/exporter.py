import json
from pathlib import Path

from shapely.geometry import shape
from shapely.ops import unary_union
import simplekml


def geojson_to_kml(input_geojson, output_kml, tolerance=0.0005):
    """
    GeoJSON → Googleマイマップ用KML
    """

    with open(input_geojson, "r", encoding="utf-8") as f:
        data = json.load(f)

    geometries = []

    for feature in data["features"]:
        geometries.append(shape(feature["geometry"]))

    geom = unary_union(geometries)
    geom = geom.simplify(tolerance, preserve_topology=True)

    kml = simplekml.Kml()

    if geom.geom_type == "Polygon":
        polygons = [geom]
    else:
        polygons = list(geom.geoms)

    for poly in polygons:
        p = kml.newpolygon(
            name="通勤圏",
            outerboundaryis=list(poly.exterior.coords)
        )

        p.style.polystyle.fill = 1
        p.style.polystyle.outline = 1

    Path(output_kml).parent.mkdir(exist_ok=True)

    kml.save(output_kml)

    print("保存:", output_kml)


def places_to_kml(features, output_kml):
    """
    施設一覧 → KML
    """

    kml = simplekml.Kml()

    for feature in features:

        p = feature["properties"]

        lat = feature["geometry"]["coordinates"][1]
        lon = feature["geometry"]["coordinates"][0]

        point = kml.newpoint(
            name=p.get("name", "名称なし"),
            coords=[(lon, lat)]
        )

        point.description = (
            f"住所：{p.get('formatted', '')}\n"
            f"距離：{p.get('distance', '')}m"
        )

    Path(output_kml).parent.mkdir(exist_ok=True)

    kml.save(output_kml)

    print("保存:", output_kml)