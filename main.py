import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

print("Libraries Imported Successfully!")

# Load Dataset
data = pd.read_csv("car data.csv")

print("Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(data.shape)

print("\nFirst 5 Rows:")
print(data.head())

# Dataset Information
print("\nDataset Information:")
print(data.info())

# Column Names
print("\nDataset Columns:")
print(data.columns)

# Missing Values
print("\nMissing Values:")
print(data.isnull().sum())

# Duplicate Rows
print("\nDuplicate Rows:")
print(data.duplicated().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(data.describe())

# Clean Column Names
data.columns = data.columns.str.strip()

print("\nCleaned Column Names:")
print(data.columns)

# Data Types
print("\nData Types:")
print(data.dtypes)

# Check Unique Values
print("\nFuel Type:")
print(data["Fuel_Type"].unique())

print("\nSelling Type:")
print(data["Selling_type"].unique())

print("\nTransmission:")
print(data["Transmission"].unique())

# Encode Categorical Columns

data.replace({
    'Fuel_Type': {
        'Petrol': 0,
        'Diesel': 1,
        'CNG': 2
    },
    'Selling_type': {
        'Dealer': 0,
        'Individual': 1
    },
    'Transmission': {
        'Manual': 0,
        'Automatic': 1
    }
}, inplace=True)

print("\nCategorical Data Encoded Successfully!")

print(data.head())

# Remove Car_Name Column

data = data.drop("Car_Name", axis=1)

print("\nCar_Name Column Removed!")

print(data.head())

# Split Features and Target

X = data.drop("Selling_Price", axis=1)

y = data["Selling_Price"]

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)

# Split Data into Training and Testing Sets

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

# Train the liner regression Model

model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# Make Predictions

y_pred = model.predict(X_test)

print("\nFirst 5 Predictions:")
print(y_pred[:5])


# Model Evaluation

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Performance")

print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("R2 Score:", r2)

# Actual vs Predicted Prices graph

plt.figure(figsize=(8,6))

plt.scatter(y_test, y_pred)

plt.xlabel("Actual Selling Price")
plt.ylabel("Predicted Selling Price")
plt.title("Actual vs Predicted Car Prices")

plt.tight_layout()
plt.show()

# Histogram of Selling Price

plt.figure(figsize=(8,6))

plt.hist(data["Selling_Price"], bins=20)

plt.title("Distribution of Selling Prices")
plt.xlabel("Selling Price")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()

# Correlation Heatmap

plt.figure(figsize=(8,6))

sns.heatmap(data.corr(), annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.show()

# Present Price vs Selling Price

plt.figure(figsize=(8,6))

plt.scatter(data["Present_Price"], data["Selling_Price"])

plt.title("Present Price vs Selling Price")
plt.xlabel("Present Price")
plt.ylabel("Selling Price")

plt.tight_layout()
plt.show()