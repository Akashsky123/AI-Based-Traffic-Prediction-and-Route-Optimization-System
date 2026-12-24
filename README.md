# AI-Based-Traffic-Prediction-and-Route-Optimization-System
# 🚦 AI-Based Traffic Prediction and Route Optimization System

An intelligent traffic management system that uses **Machine Learning and Graph Algorithms** to predict road traffic conditions and recommend the fastest route between two locations.

The project combines a **Random Forest Regressor** with **Dijkstra's Shortest Path Algorithm** to estimate road travel times and optimize routes based on predicted traffic conditions.

---

##  Table of Contents

- Overview
- Problem Statement
- Objectives
- Key Features
- Technology Stack
- System Architecture
- Machine Learning Model
- Route Optimization Algorithm
- Dataset Description
- Project Structure
- Installation and Setup
- Running the Project
- API Endpoints
- Model Evaluation
- Working of the Project
- Limitations
- Future Enhancements
- References

---

## Overview

Traffic congestion is one of the major challenges in modern urban transportation. Traditional navigation systems generally depend on road distances and available traffic information.

This project introduces an AI-based approach that predicts road travel times using historical and simulated traffic data.

The predicted travel times are then used by Dijkstra's algorithm to identify the fastest available route.

The application provides an interactive web dashboard where users can select their source and destination, specify departure conditions, and receive optimized route recommendations.

**Project Type:** Academic / Machine Learning / Web Development

**Application:** Intelligent Transportation System

---

##  Problem Statement

Urban traffic congestion causes unnecessary travel delays, increased fuel consumption, and inefficient transportation.

Selecting the shortest-distance route does not always guarantee the fastest journey.

Therefore, an intelligent system is required that can:

1. Predict traffic conditions on individual road segments.
2. Estimate travel time based on traffic-related features.
3. Compare alternative routes.
4. Recommend the route with minimum predicted travel time.

---

## Objectives

- Develop a Machine Learning model for traffic travel-time prediction.
- Analyze the impact of time, day, weather, and road characteristics.
- Implement Dijkstra's algorithm for traffic-aware route optimization.
- Build an interactive web application using Flask.
- Visualize optimized routes using interactive maps.
- Evaluate the prediction model using standard regression metrics.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| Traffic Prediction | Predicts road travel time using Random Forest |
| Route Optimization | Finds the fastest route using Dijkstra |
| Interactive Map | Displays routes using Leaflet and OpenStreetMap |
| Alternative Routes | Compares fastest and shortest-distance routes |
| Congestion Analysis | Displays estimated traffic conditions |
| ML Evaluation | Calculates MAE, RMSE, and R² score |
| Web Dashboard | User-friendly Flask-based interface |

---

##  Technology Stack

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Random Forest Regressor
- Pandas
- NumPy

### Backend
- Flask
- Python REST APIs

### Frontend
- HTML5
- CSS3
- JavaScript

### Map Visualization
- Leaflet.js
- OpenStreetMap

### Route Optimization
- NetworkX
- Dijkstra's Shortest Path Algorithm

### Model Storage
- Joblib

---

##  System Architecture

```text
             User Input
                 |
                 v
        Flask Web Application
                 |
                 v
       Traffic Data Processing
                 |
                 v
       Random Forest ML Model
                 |
                 v
      Predicted Road Travel Time
                 |
                 v
         Road Network Graph
                 |
                 v
       Dijkstra Route Optimization
                 |
                 v
         Fastest Route Selection
                 |
                 v
           Interactive Map
```

---

##  Machine Learning Model

The project uses a **Random Forest Regressor** to predict the expected travel time of a road segment.

Random Forest is an ensemble learning algorithm that combines multiple decision trees to generate predictions.

### Input Features

| Feature | Description |
|---|---|
| distance_km | Distance of the road segment |
| speed_limit | Maximum permitted road speed |
| hour | Hour of the day |
| day_of_week | Day of the week |
| rain | Weather condition (0 or 1) |

### Target Variable

`travel_time_min`

The model predicts the expected travel time in minutes.

### Training Process

1. Generate or load the traffic dataset.
2. Perform data preprocessing.
3. Separate input features and target variable.
4. Split the dataset into training and testing sets.
5. Train the Random Forest Regressor.
6. Evaluate the trained model.
7. Save the model using Joblib.

---

##  Route Optimization Algorithm

The system uses **Dijkstra's Shortest Path Algorithm** to identify the fastest route.

Every road segment is represented as an edge in a weighted graph.

The predicted travel time becomes the weight of each edge.

The algorithm finds the route with the minimum total predicted travel time.

### Mathematical Representation

\[
R^* = \arg\min_R \sum_{e \in R} \hat{t}_e
\]

Where:

- \(R^*\) = Optimal route.
- \(R\) = Possible route.
- \(\hat{t}_e\) = Predicted travel time of a road segment.

The application also calculates the shortest-distance route for comparison.

---

## 📊 Dataset Description

The project uses a synthetically generated traffic dataset containing approximately **12,000 records**.

### Dataset Features

| Column | Description |
|---|---|
| distance_km | Road distance |
| speed_limit | Road speed limit |
| hour | Departure hour |
| day_of_week | Day number |
| rain | Rain condition |
| travel_time_min | Simulated travel time (target) |

### Dataset Generation

Run the following command:

```bash
python generate_dataset.py
```

The generated dataset is stored in:

```text
data/traffic_data.csv
```

**Note:** The current implementation uses simulated traffic observations and a demonstration road network around Delhi. It does not use live traffic measurements or represent actual Delhi traffic predictions.

---

## Project Structure

```text
ai_traffic_project/
│
├── app.py
├── road_network.py
├── generate_dataset.py
├── train_model.py
├── routing.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── traffic_data.csv
│
├── models/
│   ├── traffic_model.joblib
│   └── metrics.json
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── app.js
```

---

##  Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Traffic-Prediction-and-Route-Optimization.git
```

### 2. Navigate to Project Directory

```bash
cd AI-Traffic-Prediction-and-Route-Optimization
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Generate Dataset

```bash
python generate_dataset.py
```

### 7. Train Machine Learning Model

```bash
python train_model.py
```

This generates the trained model and evaluation metrics inside the `models/` directory.

---

## ▶️ Running the Project

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

### How to Use

1. Open the web application.
2. Select the source location.
3. Select the destination location.
4. Enter the departure hour.
5. Select the day of the week.
6. Select the weather condition.
7. Click on **Find Fastest Route**.
8. View the recommended route, predicted travel time, and alternative route on the map.

---

##  API Endpoints

The Flask application provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the web dashboard |
| GET | `/api/locations` | Returns available locations |
| POST | `/api/route` | Calculates optimized routes |

### Example API Request

**POST `/api/route`**

```json
{
  "source": "A",
  "destination": "H",
  "hour": 8,
  "day_of_week": 0,
  "rain": 1
}
```

The response contains route information, predicted travel time, distance, and alternative route details.

---

##  Model Evaluation

The Random Forest model is evaluated using three standard regression metrics.

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 0.256 |
| Root Mean Squared Error (RMSE) | 0.329 |
| R² Score | 0.9602 |

**Dataset Split:**
- Training Data: 80% (9,600 records)
- Testing Data: 20% (2,400 records)

### Interpretation

- MAE measures the average absolute prediction error.
- RMSE penalizes larger prediction errors.
- R² measures how much target-variable variation is explained by the model.

These results are obtained from the generated synthetic dataset and should not be interpreted as real-world traffic prediction accuracy.

---

##  Working of the Project

**Step 1: User Input**

The user selects the source, destination, departure hour, day, and weather.

**Step 2: Data Processing**

The system prepares the required input features.

**Step 3: Traffic Prediction**

The trained Random Forest model predicts the travel time of each relevant road segment.

**Step 4: Graph Construction**

The road network is represented as a weighted graph.

**Step 5: Route Optimization**

Dijkstra's algorithm calculates the route with minimum predicted travel time.

**Step 6: Result Visualization**

The Flask application displays the optimized route, estimated travel time, and alternative route on the interactive map.

---

##  Limitations

- The current dataset is synthetic rather than collected from real traffic sensors.
- The road network is a demonstration network.
- Weather information is provided manually.
- The system does not currently consume live traffic APIs.
- Prediction accuracy on real-world traffic has not yet been established.

---

##  Future Enhancements

The project can be extended with the following features:

1. **Real-Time Traffic Integration:** Integrate Google Maps or other traffic data APIs.
2. **Advanced ML Models:** Implement XGBoost, LSTM, or other time-series models.
3. **Weather API Integration:** Automatically collect weather information.
4. **Dynamic Route Updates:** Recalculate routes when traffic conditions change.
5. **Larger Road Network:** Integrate real OpenStreetMap road networks.
6. **Mobile Application:** Develop an Android or React Native application.
7. **Traffic Visualization:** Introduce advanced congestion heatmaps.

---

##  Contributing

Contributions are welcome!

If you want to improve the project:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a Pull Request.

---

## 👨‍💻 Author

**Your Name**

- GitHub: [Your GitHub Profile](https://github.com/Akashsky123)
- Project: AI-Based Traffic Prediction and Route Optimization System

---

##  References

1. Scikit-learn Documentation: https://scikit-learn.org/
2. Flask Documentation: https://flask.palletsprojects.com/
3. NetworkX Documentation: https://networkx.org/
4. Leaflet Documentation: https://leafletjs.com/
5. OpenStreetMap: https://www.openstreetmap.org/

---

##  Support

If you find this project useful, consider giving this repository a ⭐ on GitHub.

**Built with Python, Machine Learning, Flask, and Graph Algorithms.**
