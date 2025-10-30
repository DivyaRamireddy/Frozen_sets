# frozen_set_methods.py
# ---------------------------------
# Author: Divya Reddy
# Description: Demonstrates various methods of the frozenset in Python

# Creating two frozensets
A = frozenset([1, 2, 3, 4, 5])
B = frozenset([4, 5, 6, 7, 8])

print("Set A:", A)
print("Set B:", B)
print("-" * 40)

# 1. union()
print("Union of A and B:", A.union(B))

# 2. intersection()
print("Intersection of A and B:", A.intersection(B))

# 3. difference()
print("Difference (A - B):", A.difference(B))

# 4. symmetric_difference()
print("Symmetric Difference of A and B:", A.symmetric_difference(B))

# 5. issubset()
print("Is A subset of B?", A.issubset(B))

# 6. issuperset()
print("Is A superset of B?", A.issuperset(B))

# 7. isdisjoint()
print("Are A and B disjoint sets?", A.isdisjoint(B))

print("-" * 40)
print("✅ All frozenset methods demonstrated successfully!")
