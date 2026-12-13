import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler

X = np.array([
    [1000, 2, 10],
    [1500, 3, 5],
    [2000, 4, 8],
    [2500, 4, 2]
])

# Min-Max Scaling
minmax = MinMaxScaler()
X_normalized = minmax.fit_transform(X)

# Standardization
standard = StandardScaler()
X_standardized = standard.fit_transform(X)

print("Original:")
print(X)

print("\nNormalized:")
print(X_normalized)

print("\nStandardized:")
print(X_standardized)