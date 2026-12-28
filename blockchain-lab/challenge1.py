from chain import *

# Two transactions in Block 3
transactions = [tx("Meena", "Asha", 10), tx("Asha", "Ravi", 5)]

# Add Block 3 to the chain
chain.append(mine(3, transactions, chain[-1]["hash"]))

# Display the blockchain
show(chain)

# Validate the chain
print(validate(chain))

# Display updated balances
print(balances(chain))
