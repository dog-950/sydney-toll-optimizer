from flask import Flask, request, jsonify
import networkx as nx

app = Flask(__name__)

# initialize graph
graph = nx.Graph()

roads = [
    ("A", "B", {"time": 10, "toll": 0}),
    ("B", "C", {"time": 5, "toll": 3}),
    ("A", "C", {"time": 20, "toll": 0}),
]

graph.add_edges_from(ebunch_to_add=roads)

@app.route("/route", methods=["GET"])

def route():
    """
    """
    start = request.args.get(key="start", default="A")
    end = request.args.get(key="end", default="C")
    use_toll = ("use_toll", "true") == "true"

    def weight(u, v, data):
        if not use_toll and data["toll"] > 0:
            return float("inf")  # avoid toll roads
        return data["time"]

    path = nx.shortest_path(graph, source=start, target=end, weight=weight)
    total_time = sum(graph[u][v]["time"] for u, v in zip(path[:-1], path[1:]))
    total_toll = sum(graph[u][v]["toll"] for u, v in zip(path[:-1], path[1:]))

    return jsonify({"path": path, "time": total_time, "toll": total_toll})

if __name__ == "__main__":
    app.run(debug=True)
