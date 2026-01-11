# Define two sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Using ^ operator
symmetric_diff = set1 ^ set2

# Alternatively, using symmetric_difference() method
symmetric_diff_method = set1.symmetric_difference(set2)

# Output the results
print("Symmetric Difference using ^ operator:", symmetric_diff)
print("Symmetric Difference using symmetric_difference() method:", symmetric_diff_method)
