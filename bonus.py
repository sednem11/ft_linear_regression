import json
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

with open("model/parameters.json", "r") as f:
    params = json.load(f)

kilometers = df["km"].values
prices = df["price"].values

theta0 = params["theta0"]
theta1 = params["theta1"]
predicted_prices = [theta0 + theta1 * x for x in kilometers]
plt.scatter(kilometers, prices, color='blue', label='Data points')
plt.xlabel('Kilometers')
plt.ylabel('Price')
plt.plot(kilometers, predicted_prices, color='red', label='Regression line')
plt.title('Car Prices vs. Kilometers and linear regression')
plt.legend()
plt.show()

errors = [pred - y for pred, y in zip(predicted_prices, prices)]
mse = sum(e**2 for e in errors) / len(errors)
rmse = mse**0.5
print(f"Root Mean Squared Error (RMSE): {rmse:.2f} €")
