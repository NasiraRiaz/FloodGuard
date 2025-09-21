from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Welcome to the Flood Risk Prediction Backend!"

@app.route('/predict_flood', methods=['POST'])
def predict_flood():
    data = request.json
    rainfall_scenario = data.get('rainfall', 'default')
    area_coords = data.get('area', {})

    dummy_prediction = {
        "scenario": rainfall_scenario,
        "area": area_coords,
        "flood_risk_map": {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "properties": {"risk_level": "High", "intensity": 0.9},
                    "geometry": {
                        "type": "Polygon",
                        "coordinates": [[
                            [-74.0060, 40.7128], [-74.0060, 40.7138],
                            [-74.0050, 40.7138], [-74.0050, 40.7128],
                            [-74.0060, 40.7128]
                        ]]
                    }
                },
                {
                    "type": "Feature",
                    "properties": {"risk_level": "Medium", "intensity": 0.5},
                    "geometry": {
                        "type": "Polygon",
                        "coordinates": [[
                            [-74.0100, 40.7150], [-74.0100, 40.7160],
                            [-74.0090, 40.7160], [-74.0090, 40.7150],
                            [-74.0100, 40.7150]
                        ]]
                    }
                }
            ]
        },
        "message": "Dummy flood prediction generated successfully!"
    }
    return jsonify(dummy_prediction)

if __name__ == '__main__':
    app.run(debug=True, port=5000)