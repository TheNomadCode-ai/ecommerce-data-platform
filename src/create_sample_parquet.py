import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data" / "parquet"
DATA_DIR.mkdir(parents=True, exist_ok=True)

customers = {
    "customer_id": [1, 2, 3, 4, 5],
    "first_name": ["Arjun", "Sushan", "Raja", "Maya", "Hari"],
    "age": [56, 54, 39, 36, 42],
    "country": ["Nepal", "Nepal", "India", "Nepal", "India"]
}

df = pd.DataFrame(customers)

df.to_parquet(
    DATA_DIR / "sample_customers.parquet",
    engine="pyarrow",
    index=False
)

print("Parquet file created!")