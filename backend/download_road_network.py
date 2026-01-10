import os
import osmnx as ox
from pathlib import Path
from constants import NETWORK_PATH, GRAPH_FILENAME
ox.settings.use_cache=True
ox.settings.log_console=True

# Download open street map for city
graph = ox.graph.graph_from_place(query="Sydney, Australia", network_type="drive")
graph = ox.add_edge_speeds(graph)
graph = ox.add_edge_travel_times(graph)

path = Path.home() / NETWORK_PATH
os.makedirs(path, exist_ok=True)
ox.save_graphml(graph, path / GRAPH_FILENAME)
