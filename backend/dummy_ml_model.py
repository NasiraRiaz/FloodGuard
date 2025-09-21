import json
import random

def predict_flood_risk(rainfall_scenario, current_map_bbox=None):
    print(f"Dummy ML model predicting for: {rainfall_scenario}, BBox: {current_map_bbox}")

    features = []
    num_features = 2 if rainfall_scenario == '100mm' else 1
    risk_level = 'High' if rainfall_scenario == '100mm' else ('Medium' if rainfall_scenario == '50mm' else 'Low')

    min_lon, min_lat, max_lon, max_lat = -74.05, 40.68, -73.95, 40.78
    if current_map_bbox:
        min_lon, min_lat, max_lon, max_lat = current_map_bbox[0], current_map_bbox[1], current_map_bbox[2], current_map_bbox[3]

    for _ in range(num_features):
        center_lon = random.uniform(min_lon + 0.01, max_lon - 0.01)
        center_lat = random.uniform(min_lat + 0.01, max_lat - 0.01)
        size = random.uniform(0.005, 0.015)

        coords = [[
            [center_lon - size, center_lat - size],
            [center_lon + size, center_lat - size],
            [center_lon + size, center_lat + size],
            [center_lon - size, center_lat + size],
            [center_lon - size, center_lat - size]
        ]]

        features.append({
            "type": "Feature",
            "properties": {"risk_level": risk_level, "scenario": rainfall_scenario},
            "geometry": {
                "type": "Polygon",
                "coordinates": coords
            }
        })

    return {
        "type": "FeatureCollection",
        "features": features
    }

if __name__ == '__main__':
    data_50mm = predict_flood_risk("50mm", [-74.0, 40.7, -73.9, 40.8])
    print("50mm scenario:", json.dumps(data_50mm, indent=2))
    data_100mm = predict_flood_risk("100mm", [-74.0, 40.7, -73.9, 40.8])
    print("100mm scenario:", json.dumps(data_100mm, indent=2))