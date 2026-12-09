import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

np.random.seed(0)
m=50;
X = np.random.randn(m).reshape(-1,1);
y = 1.5 * X + 3 + np.random.randn(m).reshape(-1,1)

model=LinearRegression()
model.fit(X,y)

new_data = np.linspace(-3, 3).reshape(-1,1)
y_pred = model.predict(new_data)
plt.xkcd()
plt.scatter(X, y);
plt.show()
