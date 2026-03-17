transactions = [int(x) for x in input("Enter transactions: ").split()]

categorized = {
    "normal": [],
    "large": [],
    "high_risk": [],
    "invalid": []
}

for t in transactions:
    if t <= 0:
        categorized["invalid"] += [t]
    elif t <= 500:
        categorized["normal"] += [t]
    elif t <= 2000:
        categorized["large"] += [t]
    else:
        categorized["high_risk"] += [t]

valid_transactions = [t for t in transactions if t > 0]

total_value = sum(valid_transactions)
num_transactions = len(transactions)

frequent = num_transactions > 5
large_spending = total_value > 5000
suspicious = len(categorized["high_risk"]) >= 3

if suspicious or (frequent and large_spending):
    risk = "High Risk"
elif frequent or large_spending:
    risk = "Moderate Risk"
else:
    risk = "Low Risk"

summary = (total_value, num_transactions, risk)

print("Categorized Transactions:", categorized)
print("Total Transaction Value:", total_value)
print("Number of Transactions:", num_transactions)
print("Risk Classification:", risk)
print("Summary Tuple:", summary)
