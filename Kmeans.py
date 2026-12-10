import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

k= np.random.choice([2,3,4,5,6,7,8])
X, _ = make_blobs(n_samples=200, centers=k, n_features=2, cluster_std=0.5)

k_range= range(1, 10)
k_inertias = []

for k in k_range:
    model = KMeans(n_clusters=k).fit(X)
    k_inertias.append(model.inertia_)

model= KMeans(n_clusters=4)
model.fit(X)
predictions= model.predict(X)

plt.scatter(X[:, 0], X[:, 1], c=predictions)
# plt.plot(k_range, k_inertias, lw=3)
plt.show()

