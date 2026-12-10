import numpy as np  #importation de la bibiothèque de calcul
import matplotlib.pyplot as plt # pour faire des graphiques
from sklearn.linear_model import LinearRegression # pour Machine learning

np.random.seed(0)
m=50;
X = np.random.randn(m).reshape(-1,1);
y = 1.5 * X + 3 + np.random.randn(m).reshape(-1,1)

model=LinearRegression()
model.fit(X,y)

new_data = np.linspace(-3, 3).reshape(-1,1)
prediction= model.predict(new_data)
plt.xkcd()
plt.scatter(X, y)
plt.plot(new_data, prediction, color='red')
plt.show()
