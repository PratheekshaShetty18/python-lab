# Experiment 12: Feature selection and train-test split 
import numpy as np
import pandas as pd
from sklearn.model_selection
import train_test_split from sklearn.preprocessing
import LabelEncoder
# Load dataset
df = pd.read_csv("Titanic.csv") 
# Select input features and target 
feature_columns = ["Pclass", "Sex", "Age", "Fare"] 
X = df[feature_columns].copy() 
y = df["Survived"].copy()
print("--- Selected Input Features ---")
print(X.head())
print("\n--- Target Attribute ---")
print(y.head())