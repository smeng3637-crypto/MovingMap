from shapely.geometry import shape, Point


def filter_inside_polygon(isojson, features):

    polygon = shape(isojson["features"][0]["geometry"])

    result = []

    for feature in features:

        lon, lat = feature["geometry"]["coordinates"]

        point = Point(lon, lat)

        if polygon.contains(point):
            result.append(feature)

    return result
