import requests
import pandas as pd

def query_macrostrat_geology(lat, lng, scale="medium"):
    url = "https://macrostrat.org/api/v2/geologic_units/map"
    params = {
        "lat": lat,
        "lng": lng,
        "scale": scale,
        "format": "json",
    }

    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()

    # Macrostrat responses can vary slightly, so inspect keys first
    print(data.keys())
    print(data)

    return data

# Example coordinate; replace with one centroid from your positive grid cells
data = query_macrostrat_geology(lat=43.0, lng=-105.0)