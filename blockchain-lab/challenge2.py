from chain import *

# Display original blockchain
print("Original Blockchain:")
show(chain)

# Delete Block 1
del chain[1]

# Display blockchain after deletion
print("\nAfter deleting Block 1:")
show(chain)

# Validate the modified blockchain
print("\nValidation:")
print(validate(chain))
