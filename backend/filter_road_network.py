#!/usr/bin/env python
import osmnx as ox
from matplotlib import pyplot as plt, use

from pathlib import Path
from constants import NETWORK_PATH, GRAPH_FILENAME

use("TkAgg")
ox.settings.use_cache=True
ox.settings.log_console=True

# Load graph
graph = ox.load_graphml(filepath=Path.home() / NETWORK_PATH / GRAPH_FILENAME)

major_highways = ["motorway", "trunk", "freeway", 
                  "primary", "secondary", "motorway_link", "tertiary", 
                  "tertiary_link", "secondary_link", "primary_link"]
gdf_nodes, gdf_edges = ox.graph_to_gdfs(graph)
filtered_edges = gdf_edges[gdf_edges['highway'].isin(["motorway", "motorway_link"])]
filtered_graph = ox.graph_from_gdfs(gdf_nodes=gdf_nodes, gdf_edges=filtered_edges)


fig, ax = ox.plot_graph(filtered_graph, bgcolor='w', node_size=0, edge_color='black', edge_linewidth=2, show=False, )

road_ref_dict = {}
for _, edge in ox.graph_to_gdfs(filtered_graph, nodes=False).fillna('').iterrows():
    centre = edge['geometry'].centroid
    try:
        if edge["name"] not in road_ref_dict:
            road_ref_dict[edge["name"]] = edge["ref"]

    except TypeError:
        if edge["name"][0] not in road_ref_dict:
            road_ref_dict[edge["name"][0]] = edge["ref"]
