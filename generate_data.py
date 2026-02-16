import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "Air temperature [K]": np.random.randint(290, 310, 1000),
    "Process temperature [K]": np.random.randint(300, 320, 1000),
    "Rotational speed [rpm]": np.random.randint(1000, 3000, 1000),
    "Torque [Nm]": np.random.randint(10, 80, 1000),
    "Tool wear [min]": np.random.randint(0, 300, 1000),
    "Machine failure": np.random.randint(0, 2, 1000)
}

df = pd.DataFrame(data)
df.to_csv("data.csv", index=False)

print("Dataset created successfully!")
