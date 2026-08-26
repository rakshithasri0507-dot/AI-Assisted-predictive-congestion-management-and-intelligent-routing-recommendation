import pandas as pd
import networkx as nx

# Load metrics
df = pd.read_csv("datasets/network_metrics.csv")
latest = df.iloc[-1]

cpu = latest["cpu_percent"]
latency = latest["latency_ms"]

# Build graph
G = nx.Graph()

G.add_edge("R1", "R2", weight=1)
G.add_edge("R2", "R3", weight=1)

best_path = nx.shortest_path(
    G,
    source="R1",
    target="R3",
    weight="weight"
)

print("\n===== NETPILOT AI =====")

if cpu > 80 or latency > 40:
    print("⚠️ Congestion Detected")
else:
    print("✅ Network Healthy")

print("Best Path:", " → ".join(best_path))
