###  Algorithm Explanation

The program takes transaction values as input and stores them in a list. It then uses a loop to go through each transaction and checks its value using conditions. Based on the value, each transaction is placed into categories like normal, large, high risk, or invalid. These categories are stored in a dictionary. A list comprehension is used to filter valid transactions and calculate the total amount. Finally, the program checks some simple rules and decides the overall risk level, which is stored in a tuple.

---

###  Additional Test Cases with Outputs

```python
# Test Case 1 (includes invalid + high risk)
transactions1 = [0, -100, 200, 800, 2500, 3000]
# Output:
# Categorized Transactions: {'normal': [200], 'large': [800], 'high_risk': [2500, 3000], 'invalid': [0, -100]}
# Total Transaction Value: 6500
# Number of Transactions: 6
# Risk Classification: Moderate Risk
# Summary Tuple: (6500, 6, 'Moderate Risk')

# Test Case 2 (only normal values)
transactions2 = [10, 50, 100, 200, 300]
# Output:
# Categorized Transactions: {'normal': [10, 50, 100, 200, 300], 'large': [], 'high_risk': [], 'invalid': []}
# Total Transaction Value: 660
# Number of Transactions: 5
# Risk Classification: Low Risk
# Summary Tuple: (660, 5, 'Low Risk')

# Test Case 3 (frequent + large spending)
transactions3 = [500, 600, 700, 800, 900, 1000]
# Output:
# Categorized Transactions: {'normal': [500], 'large': [600, 700, 800, 900, 1000], 'high_risk': [], 'invalid': []}
# Total Transaction Value: 4500
# Number of Transactions: 6
# Risk Classification: Moderate Risk
# Summary Tuple: (4500, 6, 'Moderate Risk')
```

---

###  Reflection

One logic decision I made was to first classify all transactions and then check the risk conditions separately. This made the program easier to understand and helped avoid mixing too many conditions together.
