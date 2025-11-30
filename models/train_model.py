from sklearn.linear_model import LogisticRegression
import joblib
import numpy as np

X = np.array([
    [1, 2],
    [2, 1],
    [3, 5],
    [5, 3]
])

y = np.array([0, 0, 1, 1])

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "models/baseline.joblib")
print("Saved baseline.joblib")