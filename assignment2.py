"""
Assignment-2
Cognitive Computing (UCS420)
Topics: List, Tuples, Set and Dictionary
"""

import random

# ---------------------------------------------------------------------
# Q1. Create a List L = [10, 20, 30, 40, 50, 60, 70, 80]
# ---------------------------------------------------------------------
print("=" * 60)
print("Q1: Lists")
print("=" * 60)

L = [10, 20, 30, 40, 50, 60, 70, 80]
print("Original list:", L)

# i. Add 200 and 300 to L
L.append(200)
L.append(300)
print("i.   After adding 200 and 300:", L)

# ii. Remove 10 and 30 from L
L.remove(10)
L.remove(30)
print("ii.  After removing 10 and 30:", L)

# iii. Sort L in ascending order
L.sort()
print("iii. Ascending order:", L)

# iv. Sort L in descending order
L.sort(reverse=True)
print("iv.  Descending order:", L)


# ---------------------------------------------------------------------
# Q2. Tuple of marks:
# scores = (45, 89.5, 76, 45.4, 89, 92, 58, 45)
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q2: Tuples")
print("=" * 60)

scores = (45, 89.5, 76, 45.4, 89, 92, 58, 45)
print("Scores:", scores)

# i. Highest score and its index
highest = max(scores)
print("i.   Highest score:", highest, "| Index:", scores.index(highest))

# ii. Lowest score and how many times it appears
lowest = min(scores)
print("ii.  Lowest score:", lowest, "| Appears", scores.count(lowest), "time(s)")

# iii. Reverse the tuple and return it as a list
reversed_list = list(reversed(scores))
print("iii. Reversed (as list):", reversed_list)

# iv. Check if a score (input by user) is present, print first occurrence index
search = float(input("iv.  Enter a score to search (e.g. 76): "))
if search in scores:
    print("     Score", search, "found at index", scores.index(search))
else:
    print("     Score", search, "is not present in the tuple.")


# ---------------------------------------------------------------------
# Q3. Create a list of 100 random numbers between 100 and 900.
# Print: i. all odd numbers  ii. all even numbers  iii. all prime numbers
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q3: Random numbers")
print("=" * 60)


def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


numbers = [random.randint(100, 900) for _ in range(100)]
print("Random numbers:", numbers)

odd_numbers = [n for n in numbers if n % 2 != 0]
even_numbers = [n for n in numbers if n % 2 == 0]
prime_numbers = [n for n in numbers if is_prime(n)]

print("\ni.   Odd numbers  (count = {}):".format(len(odd_numbers)))
print(odd_numbers)
print("\nii.  Even numbers (count = {}):".format(len(even_numbers)))
print(even_numbers)
print("\niii. Prime numbers (count = {}):".format(len(prime_numbers)))
print(prime_numbers)


# ---------------------------------------------------------------------
# Q4. Sets A = {34, 56, 78, 90} and B = {78, 45, 90, 23}
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q4: Sets")
print("=" * 60)

A = {34, 56, 78, 90}
B = {78, 45, 90, 23}
print("A =", A)
print("B =", B)

# i. Unique scores achieved by both teams (union)
print("i.   Union:", A.union(B))

# ii. Scores common to both teams (intersection)
print("ii.  Intersection:", A.intersection(B))

# iii. Scores exclusive to each team (symmetric difference)
print("iii. Symmetric difference:", A.symmetric_difference(B))

# iv. Is A a subset of B? Is B a superset of A?
print("iv.  Is A a subset of B?   ", A.issubset(B))
print("     Is B a superset of A? ", B.issuperset(A))

# v. Remove a score X (input by user) from A if it exists
X = int(input("v.   Enter a score X to remove from A: "))
if X in A:
    A.remove(X)
    print("     {} removed. Updated A = {}".format(X, A))
else:
    print("     {} is not present in set A.".format(X))


# ---------------------------------------------------------------------
# Q5. Rename the key 'city' to 'location' in the following dictionary.
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q5: Dictionary")
print("=" * 60)

sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"
}
print("Original:", sample_dict)

sample_dict["location"] = sample_dict.pop("city")
print("Updated: ", sample_dict)
