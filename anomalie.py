import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.neighbors import LocalOutlierFactor

np.random.seed(0)

X = np.random.randn(30, 2) * 0.2
X = np.concatenate((X, np.array([[2, 0.5]])), axis=0)
model = LocalOutlierFactor(n_neighbors=20, contamination='auto')
predictions  = model.fit_predict(X)

plt.scatter(X[:, 0], X[:, 1], c=predictions, cmap="bwr")
plt.xlim(-2, 3)
plt.ylim(-1, 1)
plt.show()
print(predictions)
print("Nombre d'anomalies :", (predictions == -1).sum())
