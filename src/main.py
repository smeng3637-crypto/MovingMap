import json

from geocoder import geocode
from isochrone import get_isochrone
from places import search_places
from save import save_places_csv
from exporter import places_to_kml

# ======================================
# 設定
# ======================================

COMPANY_ADDRESS = "テクノパイル田名工業団地"

# 通勤時間（分）
COMMUTE_TIMES = [20, 30, 40]

# 検索半径（m）
SUPERMARKET_RADIUS = 10000
KINDERGARTEN_RADIUS = 10000
ELEMENTARY_SCHOOL_RADIUS = 10000
STATION_RADIUS = 15000
BUS_STOP_RADIUS = 5000
HOSPITAL_RADIUS = 10000
PARK_RADIUS = 10000

# ======================================
# 会社住所 → 緯度経度
# ======================================

company_lon, company_lat = geocode(COMPANY_ADDRESS)

print("会社")
print(f"緯度 : {company_lat}")
print(f"経度 : {company_lon}")
print()

# ======================================
# 通勤圏作成
# ======================================

for minutes in COMMUTE_TIMES:

    print(f"{minutes}分圏 作成中...")

    iso = get_isochrone(
        company_lat,
        company_lon,
        minutes
    )

    with open(
        f"output/{minutes}min.geojson",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            iso,
            f,
            ensure_ascii=False,
            indent=2
        )

    print(f"{minutes}分圏 保存完了")

print()
print("===================================")
print("すべて完了")
print("===================================")
# ======================================
# スーパー取得
# ======================================

supermarkets = search_places(
    company_lat,
    company_lon,
    SUPERMARKET_RADIUS,
    "commercial.supermarket"
)

save_places_csv(
    supermarkets,
    "output/supermarkets.csv"
)

places_to_kml(
    supermarkets,
    "output/supermarkets.kml"
)

print("スーパー 保存完了")
# ======================================
# 保育園・幼稚園
# ======================================

kindergartens = search_places(
    company_lat,
    company_lon,
    KINDERGARTEN_RADIUS,
    "childcare"
)

save_places_csv(
    kindergartens,
    "output/kindergartens.csv"
)

places_to_kml(
    kindergartens,
    "output/kindergartens.kml"
)

print("保育園・幼稚園 保存完了")
# ======================================
# 駅取得
# ======================================

stations = search_places(
    company_lat,
    company_lon,
    STATION_RADIUS,
    "public_transport"
)

save_places_csv(
    stations,
    "output/stations.csv"
)

print("駅 保存完了")