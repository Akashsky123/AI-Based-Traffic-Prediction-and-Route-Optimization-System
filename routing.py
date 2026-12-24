"""Traffic-aware route planning with predicted travel times."""
from pathlib import Path
import joblib
import networkx as nx
import pandas as pd
from road_network import build_graph, LOCATIONS
from train_model import FEATURES

ROOT = Path(__file__).resolve().parent

class RoutePlanner:
    def __init__(self):
        model_path = ROOT / 'models' / 'traffic_model.joblib'
        if not model_path.exists():
            raise FileNotFoundError('Model missing: run generate_dataset.py and train_model.py')
        self.model = joblib.load(model_path)  # load only your own trusted model file
        self.graph = build_graph()

    def predict_network(self, hour, day, rain):
        edges = list(self.graph.edges(data=True))
        rows = [{
            'distance_km': data['distance_km'], 'speed_limit': data['speed_limit'],
            'hour': hour, 'day_of_week': day, 'rain': rain
        } for _,_,data in edges]
        predictions = self.model.predict(pd.DataFrame(rows,columns=FEATURES))
        for (u,v,data), prediction in zip(edges,predictions):
            freeflow = data['distance_km'] / data['speed_limit'] * 60
            data['travel_time_min'] = round(max(float(prediction), freeflow*0.8),3)
            ratio = data['travel_time_min'] / freeflow
            data['congestion'] = 'High' if ratio >= 1.7 else 'Medium' if ratio >= 1.3 else 'Low'

    def route_info(self, path):
        edges = [self.graph[a][b] for a,b in zip(path,path[1:])]
        return {
            'nodes': path,
            'names': [LOCATIONS[node]['name'] for node in path],
            'coordinates': [[LOCATIONS[node]['lat'], LOCATIONS[node]['lon']] for node in path],
            'distance_km': round(sum(e['distance_km'] for e in edges),2),
            'time_min': round(sum(e['travel_time_min'] for e in edges),2),
        }

    def find_routes(self, source, destination, hour, day, rain):
        if source not in self.graph or destination not in self.graph:
            raise ValueError('Invalid source or destination')
        if source == destination:
            raise ValueError('Source and destination must be different')
        if not 0 <= hour <= 23 or not 0 <= day <= 6 or rain not in (0,1):
            raise ValueError('Invalid time or weather values')
        self.predict_network(hour,day,rain)
        fastest = nx.shortest_path(self.graph,source,destination,weight='travel_time_min',method='dijkstra')
        shortest = nx.shortest_path(self.graph,source,destination,weight='distance_km',method='dijkstra')
        road_segments = [{
            'from':u,'to':v,
            'coordinates':[[LOCATIONS[u]['lat'],LOCATIONS[u]['lon']],
                           [LOCATIONS[v]['lat'],LOCATIONS[v]['lon']]],
            'congestion':d['congestion'],
            'time_min':round(d['travel_time_min'],2)
        } for u,v,d in self.graph.edges(data=True)]
        fastest_info = self.route_info(fastest)
        shortest_info = self.route_info(shortest)
        return {
            'fastest': fastest_info,
            'shortest_distance': shortest_info,
            'time_saved_min': round(max(0,shortest_info['time_min']-fastest_info['time_min']),2),
            'segments':road_segments,
            'scenario':{'hour':hour,'day_of_week':day,'rain':rain},
            'data_notice':'Simulated traffic data and illustrative road network; not live traffic.'
        }
