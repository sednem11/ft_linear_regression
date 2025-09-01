import pandas as pd
import json

df = pd.read_csv("data.csv")
kilometers = df["km"].values / 10000
price = df["price"].values / 10000

m = len(kilometers)

theta0 = 0
theta1 = 0

learningRate = 0.01
iterations = 10000000  # need many iterations because learning rate is tiny


for _ in range(iterations):
    # Compute predictions
    predictions = [theta0 + theta1 * x for x in kilometers]
    
    # Compute errors    
    errors = [pred - y for pred, y in zip(predictions, price)]
    
    # Compute temporary updates
    tmp_theta0 = learningRate * sum(errors) / m
    tmp_theta1 = learningRate * sum(e * x for e, x in zip(errors, kilometers)) / m
    
    # Simultaneously update parameters
    theta0 -= tmp_theta0
    theta1 -= tmp_theta1

# 4️⃣ Save trained parameters to JSON
params = {"theta0": theta0 * 10000, "theta1": theta1}

with open("model/parameters.json", "w") as f:
    json.dump(params, f)

print("Training complete!")
print(f"theta0: {theta0 * 10000}, theta1: {theta1}")