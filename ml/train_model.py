import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("datasets/congestion_dataset.csv")

# Features
X = df[["cpu", "latency", "bandwidth", "packet_loss"]]

# Target
y = df["congestion"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Test with sample network metrics
sample = pd.DataFrame({
    "cpu": [85],
    "latency": [70],
    "bandwidth": [90],
    "packet_loss": [2]
})

prediction = model.predict(sample)

if prediction[0] == 1:
    print("⚠️ Congestion Predicted")
else:
    print("✅ Network Healthy")
