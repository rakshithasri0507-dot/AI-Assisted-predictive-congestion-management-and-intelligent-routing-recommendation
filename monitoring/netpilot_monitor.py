import psutil
import pandas as pd
import time
from datetime import datetime
from pathlib import Path
import random

BASE_DIR = Path(__file__).resolve().parent.parent
csv_file = BASE_DIR / "datasets" / "network_metrics.csv"

try:
    while True:

        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent,
            "latency_ms": round(random.uniform(5, 50), 2),
            "packet_loss": round(random.uniform(0, 5), 2)
        }

        df = pd.DataFrame([data])

        print(df)

        df.to_csv(
            csv_file,
            mode="a",
            header=not csv_file.exists(),
            index=False
        )

        time.sleep(5)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")
