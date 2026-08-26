import psutil
import pandas as pd
import time
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
csv_file = BASE_DIR / "datasets" / "system_metrics.csv"

try:
    while True:

        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent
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
