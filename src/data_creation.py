import numpy as np
import pandas as pd
from pathlib import Path

def create_synthetic_dataset(n_samples: int = 5000, output_path: Path = None) -> pd.DataFrame:
    """
    Generates a realistic synthetic dataset for bus ticket demand prediction.

    Args:
        n_samples (int): The number of data points (rows) to generate.
        output_path (Path): Optional. If provided, saves the dataset to a CSV file.

    Returns:
        pd.DataFrame: The generated dataset.
    """
    np.random.seed(42)

    # Features
    route_ids = np.random.choice(
        ['BOG-MED', 'BOG-CAL', 'BOG-BAR', 'MED-CAR', 'BOG-VIL'],
        size=n_samples, p=[0.3, 0.25, 0.15, 0.15, 0.15]
    )
    day_of_week = np.random.randint(0, 7, size=n_samples) # 0: Lunes, 6: Domingo
    hour = np.random.randint(5, 24, size=n_samples) # Horas operativas
    is_holiday = np.random.binomial(1, 0.08, size=n_samples)
    temperature_c = np.random.normal(loc=24, scale=5, size=n_samples).clip(10, 35)
    ticket_price = np.random.normal(loc=85000, scale=20000, size=n_samples).clip(40000, 150000)
    seats_capacity = np.random.choice([38, 42], size=n_samples, p=[0.6, 0.4])

    # Target Logic (tickets_sold)
    peak_hour = ((hour >= 6) & (hour <= 9)) | ((hour >= 17) & (hour <= 20))
    weekend = (day_of_week >= 5) # Sábado y Domingo
    base_occupancy = (
        0.35
        + 0.20 * peak_hour.astype(int)
        + 0.15 * weekend.astype(int)
        + 0.12 * is_holiday
        - 0.10 * (ticket_price / 100000) # Price sensitivity
    )
    noise = np.random.normal(0, 0.08, size=n_samples)
    occupancy_ratio = np.clip(base_occupancy + noise, 0.05, 1.0)
    
    tickets_sold = np.round(occupancy_ratio * seats_capacity).astype(int)
    tickets_sold = np.clip(tickets_sold, 0, seats_capacity)

    # Create DataFrame
    df = pd.DataFrame({
        "route_id": route_ids,
        "day_of_week": day_of_week,
        "hour": hour,
        "is_holiday": is_holiday,
        "temperature_c": temperature_c,
        "ticket_price": ticket_price,
        "seats_capacity": seats_capacity,
        "tickets_sold": tickets_sold,
    })
    
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"✅ Dataset guardado en: {output_path}")

    return df

if __name__ == '__main__':
    # To run this file directly for data generation
    DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
    create_synthetic_dataset(output_path=DATA_DIR / "megabus_demand_data.csv")