import json

with open("model/parameters.json", "r") as f:
    params = json.load(f)

def predict(kilometers):
    theta0 = params["theta0"]
    theta1 = params["theta1"]
    estimated_price = theta0 + (theta1 * kilometers)
    return estimated_price

kilometer_input = float(input("Enter kilometers of the car: "))
price_scaled = max(predict(kilometer_input), 500)
if (price_scaled == 500):
    print(f"The car wont start but lowest price: {price_scaled}")
else:
    print(f"Estimated price: {price_scaled}")