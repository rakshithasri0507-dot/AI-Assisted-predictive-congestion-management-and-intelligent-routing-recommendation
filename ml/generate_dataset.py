import pandas as pd
import numpy as np

rows = 500

data = {
    "cpu": np.random.randint(1,100,rows),
    "latency": np.random.randint(1,100,rows),
    "bandwidth": np.random.randint(1,100,rows),
    "packet_loss": np.random.randint(0,10,rows)
}

df = pd.DataFrame(data)

df["congestion"] = (
    (df["cpu"] > 70) |
    (df["latency"] > 60) |
    (df["bandwidth"] > 80)
).astype(int)

df.to_csv("datasets/congestion_dataset.csv", index=False)

print(df.head())
