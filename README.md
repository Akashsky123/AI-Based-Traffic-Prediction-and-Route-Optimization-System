#  AI-Based Traffic Prediction and Route Optimization System

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-orange)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?logo=scikitlearn&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-Graph%20Theory-blue)
![Leaflet](https://img.shields.io/badge/Leaflet-199900?logo=leaflet&logoColor=white)

##  Project Overview

An Artificial Intelligence-based traffic prediction and route optimization system that combines Machine Learning and graph-based algorithms to recommend efficient travel routes.

The system uses a Random Forest regression model to estimate travel times under different traffic conditions and Dijkstra's algorithm to determine the fastest route between selected locations.

An interactive web interface enables users to visualize traffic conditions, explore routes, and compare travel alternatives.

##  Project Objectives

- Predict traffic-dependent travel time using Machine Learning.
- Identify the fastest route between source and destination.
- Analyze the impact of time, day and rainfall on travel duration.
- Integrate predictive analytics with graph optimization.
- Demonstrate intelligent transportation planning.

##  Key Features

- Machine Learning-based travel-time prediction.
- Intelligent route optimization using Dijkstra's algorithm.
- Interactive map visualization.
- Synthetic dataset containing 12,000 observations.
- Time and weather-based traffic estimation.
- Fastest-route and shortest-distance route comparison.
- Flask-based REST API.
- Model performance evaluation.

##  Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Random Forest | Travel-time prediction |
| Scikit-learn | Machine Learning |
| NetworkX | Graph-based route optimization |
| Dijkstra's Algorithm | Optimal path calculation |
| Flask | Backend and REST API |
| HTML, CSS, JavaScript | Frontend interface |
| Leaflet.js | Interactive map visualization |
| OpenStreetMap | Background map tiles |

##  System Architecture

```mermaid
flowchart TD
    A[Simulated Traffic Dataset] --> B[Data Preprocessing]
    B --> C[Random Forest Regression]
    C --> D[Trained ML Model]
    E[User Input] --> F[Flask Backend]
    D --> F
    F --> G[Travel Time Prediction]
    G --> H[Weighted Road Network]
    H --> I[Dijkstra Algorithm]
    I --> J[Optimized Route]
    J --> K[Interactive Map Dashboard]
```

##  Algorithms Used

### 1. Random Forest Regression

Random Forest combines multiple decision trees to estimate travel duration for road segments under different traffic scenarios.

Prediction considers contextual information such as:

- Road segment characteristics
- Hour of the day
- Day of the week
- Rainfall conditions

### 2. Dijkstra's Algorithm

Dijkstra's algorithm efficiently calculates the minimum-cost path in a weighted graph.

In this project, predicted segment travel times serve as edge weights, allowing the routing algorithm to recommend a faster route rather than relying only on physical distance.

##  Project Structure

```text
AI-Based-Traffic-Prediction-and-Route-Optimization-System/
│
├── models/
├── static/
├── templates/
├── app.py
├── generate_dataset.py
├── train_model.py
├── road_network.py
├── routing.py
├── requirements.txt
├── .gitignore
└── README.md
```

##  How It Works

1. Generate synthetic traffic observations for a simulated road network.
2. Train a
