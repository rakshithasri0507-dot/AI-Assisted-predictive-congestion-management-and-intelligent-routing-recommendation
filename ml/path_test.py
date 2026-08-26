import networkx as nx

G = nx.Graph()

G.add_weighted_edges_from([
    ("R1", "R2", 10),
    ("R2", "R3", 10),
    ("R1", "R3", 50)
])

path = nx.shortest_path(
    G,
    source="R1",
    target="R3",
    weight="weight"
)

print("Best Path:", path)
