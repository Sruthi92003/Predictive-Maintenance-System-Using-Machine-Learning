import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("machine_maintenance.csv")

print("Columns:", df.columns)

# Drop non-numeric columns
df = df.drop(columns=["machine_id", "plant_location"])

# Features (all except last column)
X = df.drop("failure_within_7days", axis=1)

# Target
y = df["failure_within_7days"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("maintenance_model.pkl", "wb"))

print("✅ Model trained and saved successfully!")
