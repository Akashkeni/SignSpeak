# backend/train_model.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

# Define the path to the dataset
DATA_FILE = os.path.join('data', 'landmark_dataset.csv')

# Define the path for the output model file
MODEL_FILE = 'model.joblib'

# --- 1. Load the Data ---
print("Loading dataset...")
df = pd.read_csv(DATA_FILE)

# --- ADD THESE DEBUG LINES ---
print(f"Shape of the dataframe after loading: {df.shape}")
print(f"Is the dataframe empty? {df.empty}")
# -----------------------------

# Separate features (landmark coordinates) and labels
X = df.drop('label', axis=1)  # Features
y = df['label'].astype(str)  # Ensure all labels are strings             # Labels

# --- 2. Split the Data ---
# Split data into 80% training and 20% testing
print("Splitting data into training and testing sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# --- 3. Train the Model ---
# We use a RandomForestClassifier, which is a powerful and popular choice for this type of task.
print("Training the model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# --- 4. Evaluate the Model ---
print("Evaluating the model...")
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

# --- 5. Save the Model ---
print(f"Saving the trained model to {MODEL_FILE}...")
joblib.dump(model, MODEL_FILE)

print("Model training complete and saved successfully! ✅")