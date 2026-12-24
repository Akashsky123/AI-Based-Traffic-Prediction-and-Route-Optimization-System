"""Illustrative fictional road graph, positioned near central Delhi for map display."""
import math
import networkx as nx

LOCATIONS = {
    'A': {'name': 'North Gate', 'lat': 28.651, 'lon': 77.209},
    'B': {'name': 'Market Square', 'lat': 28.650, 'lon': 77.225},
    'C': {'name': 'University Road', 'lat': 28.639, 'lon': 77.200},
    'D': {'name': 'Central Junction', 'lat': 28.639, 'lon': 77.217},
    'E': {'name': 'City Hospital', 'lat': 28.638, 'lon': 77.235},
    'F': {'name': 'South Park', 'lat': 28.625, 'lon': 77.206},
    'G': {'name': 'Metro Hub', 'lat': 28.625, 'lon': 77.224},
    'H': {'name': 'East Terminal', 'lat': 28.625, 'lon': 77.243},
}
CONNECTIONS = [
    ('A','B',40),('A','C',35),('A','D',45),('B','D',35),('B','E',50),
    ('C','D',30),('C','F',35),('D','E',35),('D','F',30),('D','G',40),
    ('E','G',35),('E','H',50),('F','G',30),('G','H',40),('B','H',55),
]

def distance_km(a, b):
    x, y = LOCATIONS[a], LOCATIONS[b]
    p1, p2 = math.radians(x['lat']), math.radians(y['lat'])
    dp = p2 - p1
    dl = math.radians(y['lon'] - x['lon'])
    h = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return round(6371 * 2 * math.atan2(math.sqrt(h), math.sqrt(1-h)), 3)

def build_graph():
    g = nx.Graph()
    for node, info in LOCATIONS.items():
        g.add_node(node, **info)
    for u, v, speed in CONNECTIONS:
        km = distance_km(u,v) * 1.18  # illustrative winding-road adjustment
        g.add_edge(u, v, distance_km=round(km,3), speed_limit=speed)
    return g
