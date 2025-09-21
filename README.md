# FloodGuard: Flood Risk Prediction & Mapping Tool

## Project Overview

FloodGuard is an innovative application designed to predict flood-prone areas and visualize these predictions on interactive maps. Leveraging a powerful combination of machine learning (ML) and Geographic Information Systems (GIS), the tool empowers users to understand, prepare for, and mitigate the impacts of flooding by providing clear, actionable insights.

---

### Video Walkthrough

Click the image below to watch a full video demonstration of the application's features, including navigating between pages, interacting with the map controls, and observing dynamic updates based on scenario selections.

[![Video Walkthrough](./screenshots/Homepage.png)](./screen_recording.mp4)

---

### Key Features & Screenshots

**1. ML-Powered Flood Prediction:** Utilizes advanced machine learning models (XGBoost, as demonstrated, with support for Random Forest/CNN) trained on critical environmental data (elevation, rainfall, river proximity) to identify and categorize flood risk areas into Low, Medium, and High levels.

**2. Interactive Heatmaps:** Visualizes flood predictions as dynamic heatmaps over real-world maps, offering an intuitive understanding of risk distribution.
![Heatmap Page Screenshot](./screenshots/Heatmap%20Page.png)

**3. Rainfall Scenario Simulation:** Allows users to select various rainfall scenarios to observe how different precipitation levels might influence flood spread and risk, aiding proactive planning.
![Heatmap Page showing markers Screenshot](./screenshots/Heatmap%20Page%20showing%20markers.png)


**4. GeoServer/PostGIS Integration:** Integrates with GeoServer and PostGIS for robust management and serving of spatial data, ensuring efficient and scalable GIS operations (demonstrated in the Flood Map page).
![Flood Map Page Screenshot](./screenshots/Flood%20Map%20Page.png)

**5. Modern Web Interface:** A user-friendly and responsive frontend built with React and Leaflet.js, providing seamless interaction with the map and prediction controls.
![Homepage Screenshot](./screenshots/Homepage.png)

**6. Informative Pages:** Includes dedicated 'About Us' and 'FAQ' pages to provide detailed information about the tool's mission, technology, and usage.
![About Us Page Screenshot](./screenshots/About%20Us%20Page.png)
![FAQ Page Screenshot](./screenshots/FAQ%20Page.png)


---

## Technical Stack

*   **Backend (ML & API):** Python (Flask, potentially scikit-learn, PyTorch for ML model development)
*   **Spatial Data Management:** GeoServer, PostGIS
*   **Frontend (UI):** React.js, Leaflet.js (with react-leaflet)

---

## Setup and Installation

### Prerequisites

*   Python 3.x
*   Node.js and npm (or yarn)
*   GeoServer (running, typically on `http://localhost:8080/geoserver`)
*   PostGIS (installed and configured with PostgreSQL)
*   A spatial database named `flood_prediction` (or similar) in PostGIS, containing a layer (e.g., `flood_predictions`) that GeoServer can publish.

### 1. Backend Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/NasiraRiaz/FloodGuard
    cd FloodGuard/backend
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate # On Windows: `venv\Scripts\activate`
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    (Ensure `requirements.txt` contains `flask`, `flask-cors`, and any ML libraries like `pandas`, `numpy`, `scikit-learn` if your actual model uses them.)
4.  **Run the Flask application:**
    ```bash
    python app.py
    ```
    The backend API will run on `http://localhost:5000`.
    ![Backend Console Screenshot](./screenshots/Backend%20Console.png)

### 2. Frontend Setup

1.  **Navigate to the frontend directory:**
    ```bash
    cd ../frontend
    ```
2.  **Install Node.js dependencies:**
    ```bash
    npm install
    # or yarn install
    ```
3.  **Start the React development server:**
    ```bash
    npm start
    # or yarn start
    ```
    The frontend application will open in your browser, usually at `http://localhost:3000`.

### 3. GeoServer and PostGIS Setup (Crucial for FloodMapPage)

1.  **Ensure PostgreSQL with PostGIS is running.**
2.  **Create a database:** `CREATE DATABASE flood_prediction;`
3.  **Load your spatial data:** Populate the `flood_prediction` database with your flood prediction polygons/points. This data is what GeoServer will serve.
4.  **Configure GeoServer:**
    *   Access GeoServer admin interface (e.g., `http://localhost:8080/geoserver/web/`).
    *   **Create a Workspace:** e.g., `flood_prediction`.
    *   **Create a Store:** Connect to your PostGIS database.
    *   **Publish a Layer:** Publish your spatial table (e.g., `flood_predictions`) from the PostGIS store as a WMS layer.
    *   **Apply Styles:** Create and apply SLD styles (e.g., `flood_prediction_style`, `flood_predictions_heatmap_style`) in GeoServer to render your data with appropriate colors for risk levels and as a heatmap. The `FloodMapPage.js` expects these styles to be available.
    ![GeoServer Admin Screenshot](./screenshots/GeoServer%20Admin.png)


---

## Usage

1.  **Homepage:** Provides an overview of the tool and quick navigation.
2.  **About Us:** Learn more about the project's mission, technology, and team.
3.  **FAQ:** Find answers to common questions about flood prediction.
4.  **RISK MAP (GeoServer-powered):** Explore flood predictions served directly from GeoServer. Use the control panel to filter by rainfall scenario and risk level.
5.  **HEATMAP (Client-side ML data):** Visualize flood risk as interactive heatmaps using pre-processed data from the `public/flood_predictions_with_risk.csv` file (derived from a real XGBoost ML model). Select different rainfall scenarios to see dynamic updates. You can also toggle individual markers for precise risk information.

---

## What I have done in detail:

*   **Frontend Development (React.js):**
    *   Developed a responsive user interface using React.js, including navigation (`Header.js`, `Footer.js`), a compelling `HomePage.js`, informative `AboutUsPage.js` and `FAQPage.js`.
    *   Implemented interactive mapping capabilities using `react-leaflet` on two distinct pages:
        *   `FloodMapPage.js`: Integrates with GeoServer by consuming WMS layers, allowing filtering based on rainfall scenarios and risk levels via `cql_filter` parameters. This demonstrates direct interaction with a spatial server.
        *   `HeatmapPage.js`: Dynamically generates client-side heatmaps using `leaflet.heat` from pre-analyzed `.csv` data (`public/flood_predictions_with_risk.csv`). This page specifically showcases the visualization of predictions from our **real XGBoost ML model output**. It also includes controls for scenario selection and toggling heatmap/marker visibility.
    *   Managed state and user interactions effectively for map controls and form submissions.
*   **Backend Development (Python Flask):**
    *   Set up a Python Flask application (`app.py`) as an API endpoint, designed to integrate with machine learning models.
    *   Implemented CORS to allow seamless communication with the React frontend.
    *   Created a placeholder `predict_flood` API route, illustrating where a live ML model's prediction logic would reside.
    *   Provided `dummy_ml_model.py` as an example structure for how ML prediction functions would be organized, although the primary heatmap data is currently sourced from a static CSV.
*   **Machine Learning Integration:**
    *   While `app.py` currently uses dummy data for demonstration, the `HeatmapPage.js` directly utilizes `flood_predictions_with_risk.csv`, which is a concrete output from an **XGBoost machine learning model**. This CSV contains predicted flood risk levels (Low/Medium/High) and probabilities based on relevant geographical and environmental factors.
    *   The `About Us` and `FAQ` pages explicitly mention the use of **Random Forest, XGBoost, and CNNs with Python's scikit-learn and PyTorch** for the ML component, outlining the foundational methodology.
*   **GIS Integration (GeoServer & PostGIS):**
    *   Configured GeoServer to serve spatial data (flood prediction polygons/points) from a PostGIS database.
    *   Used `WMSTileLayer` in `FloodMapPage.js` to fetch and display these layers, demonstrating the capability to visualize GeoServer-published data, including applying server-side styles for representation.
    *   The project structure anticipates the loading of elevation, rainfall, and river proximity data into PostGIS, which GeoServer would then access.

---

## Contribution

This project was developed by NASIRA RIAZ.
