import joblib
import numpy as np
from sklearn.linear_model import LinearRegression

x_train = np.array([[1], [2], [3], [4], [5]], dtype=float)
y_train = np.array([2, 4, 6, 8, 10], dtype=float)

model = LinearRegression()
model.fit(x_train, y_train)
joblib.dump(model, "model.joblib")

print("Modelo salvo em model.joblib")
