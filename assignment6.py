"""
UCS420: Cognitive Computing
Assignment 6 - NumPy-II

Requirements: pip install numpy
"""

import numpy as np

# ---------------------------------------------------------------------
# Q1. Sensor readings (no for loops used anywhere)
# ---------------------------------------------------------------------
print("=" * 60)
print("Q1: Sensor readings")
print("=" * 60)

temperature = np.array([25, 28, 31, 35, 38, 27, 33, 40])
print("Original readings:", temperature)

# a. Add 2 degrees C to every reading (vectorization)
corrected = temperature + 2
print("a. After adding 2 C:      ", corrected)

# b. Convert Celsius to Fahrenheit: F = (9/5) * C + 32
fahrenheit = (9 / 5) * temperature + 32
print("b. In Fahrenheit:         ", fahrenheit)

# c. Readings greater than 32 C (Boolean indexing)
mask = temperature > 32
print("c. Readings > 32 C:       ", temperature[mask])

# d. Count of readings exceeding 32 C
count = np.sum(mask)          # True counts as 1, False as 0
print("d. Number of readings > 32:", count)

# e. Explanation
print("""
e. Vectorization and Boolean indexing vs. explicit loops:
   - Vectorized operations (temperature + 2) run in compiled C code inside
     NumPy, so the whole array is processed at once. A Python for loop
     handles one element at a time and pays interpreter overhead on every
     step, which is much slower on large data.
   - NumPy arrays store values of one type in a contiguous block of memory,
     which is fast for the CPU to read and allows SIMD optimisation.
   - Boolean indexing (temperature[temperature > 32]) filters data in a
     single expression, with no manual if-checks or appending to a list.
   - The code is also shorter, clearer and less error-prone.
""")


# ---------------------------------------------------------------------
# Q2. Daily steps of four users over three days
# ---------------------------------------------------------------------
print("=" * 60)
print("Q2: Steps matrix")
print("=" * 60)

steps = np.array([
    [5000, 6200, 7100],
    [8000, 7500, 9000],
    [4500, 5100, 4800],
    [9000, 8500, 9500]
])
print(steps)

# a. Total steps recorded
print("\na. Total steps:", steps.sum())

# b. Mean number of steps
print("b. Mean steps:", steps.mean())

# c. Maximum and minimum values
print("c. Maximum:", steps.max(), "| Minimum:", steps.min())

# d. Total steps for each day (axis=0: down the rows, one value per column)
print("d. Total per day (axis=0): ", steps.sum(axis=0))

# e. Total steps for each user (axis=1: across the columns, one per row)
print("e. Total per user (axis=1):", steps.sum(axis=1))

# f. Position of the maximum using argmax()
flat_index = steps.argmax()                       # index in the flattened array
user, day = np.unravel_index(flat_index, steps.shape)
print("f. argmax (flattened index):", flat_index)
print("   Position -> User {} (row {}), Day {} (column {}), value = {}"
      .format(user + 1, user, day + 1, day, steps[user, day]))


# ---------------------------------------------------------------------
# Q3. Slicing, copies, reshaping and flattening
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q3: Slicing, views and copies")
print("=" * 60)

# a. Create the array
original = np.array([1, 2, 3, 4, 5, 6])
print("a. original:", original)

# b. Slice from index 1 to 4 (4 is excluded, as usual in Python slicing)
subset = original[1:4]
print("b. subset = original[1:4]:", subset)

# c. Modify the first element of subset (a slice is a VIEW of the original)
subset[0] = 999
print("c. After subset[0] = 999")
print("   original:", original)
print("   subset:  ", subset)
print("   -> The original also changed, because a slice shares memory.")

# d. Slice with .copy() (an independent array)
original = np.array([1, 2, 3, 4, 5, 6])          # reset for a clean demo
copied = original[1:4].copy()
copied[0] = 500
print("\nd. After copied[0] = 500")
print("   original:", original)
print("   copied:  ", copied)
print("   -> The original is unchanged, because .copy() makes a new array.")

# e. Numbers 1 to 12 reshaped into a 3 x 4 matrix
matrix = np.arange(1, 13).reshape(3, 4)
print("\ne. 3 x 4 matrix:")
print(matrix)

# f. Indexing and slicing
print("\nf. First row:               ", matrix[0])
print("   Last row:                ", matrix[-1])
print("   Second column:           ", matrix[:, 1])
print("   Rows 1-2, columns 2-3:")
print(matrix[1:3, 2:4])        # zero-based indices: rows 1,2 and columns 2,3

# g. Flatten using flatten() and ravel()
flat = matrix.flatten()
rav = matrix.ravel()
print("\ng. flatten():", flat)
print("   ravel():  ", rav)

# h. Modify the array returned by ravel()
rav[0] = 100
print("\nh. After rav[0] = 100, the original matrix is:")
print(matrix)
print("   -> The original IS affected (ravel returns a view when possible).")

# i. Modify the array returned by flatten()
matrix = np.arange(1, 13).reshape(3, 4)          # reset for a clean demo
flat = matrix.flatten()
flat[0] = 200
print("\ni. After flat[0] = 200, the original matrix is:")
print(matrix)
print("   -> The original is NOT affected (flatten always returns a copy).")

# j. Attributes of the 3 x 4 matrix
print("\nj. shape:", matrix.shape)
print("   ndim: ", matrix.ndim)
print("   size: ", matrix.size)
print("   dtype:", matrix.dtype)


# ---------------------------------------------------------------------
# Q4. Predicting an assistance score (Ordinary Least Squares)
# Features: sleep hours, activity level, stress level
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q4: Ordinary Least Squares")
print("=" * 60)

X = np.array([
    [6, 70, 3],
    [5, 50, 6],
    [8, 80, 2],
    [4, 30, 8]
])
y = np.array([40, 65, 30, 85])

# a. Shape and dimensions of X
print("a. Shape of X:", X.shape, "(4 users, 3 features)")
print("   Dimensions (ndim):", X.ndim)

# b. Transpose
print("\nb. X.T =")
print(X.T)
print("""   The transpose swaps rows and columns. X has one row per user and one
   column per feature; X.T has one row per feature (sleep, activity, stress)
   and one column per user. Each row of X.T lists one feature across all users.""")

# c. Matrix product X.T @ X
XtX = X.T @ X
print("\nc. X.T @ X =")
print(XtX)
print("   Shape:", XtX.shape, "(a 3 x 3 matrix, one row/column per feature)")

# d. Inverse of X.T @ X
# X itself is 4 x 3 (not square), so it cannot be inverted. X.T @ X is square,
# so we invert that, provided its determinant is not (close to) zero.
print("\nd. Determinant of X.T @ X:", np.linalg.det(XtX))
XtX_inv = np.linalg.inv(XtX)
print("   Inverse of X.T @ X =")
print(XtX_inv)

# e. OLS: beta = (X.T X)^-1 X.T y
beta = XtX_inv @ X.T @ y
print("\ne. Coefficients beta = (X.T X)^-1 X.T y")
print("   Sleep hours  :", beta[0])
print("   Activity     :", beta[1])
print("   Stress level :", beta[2])

# f. Meaning of the coefficients
print("""
f. Each coefficient shows how much the predicted assistance score changes
   when that feature increases by 1 unit, with the other two features held
   constant:
     - beta[0] belongs to sleep hours,
     - beta[1] belongs to activity level,
     - beta[2] belongs to stress level.
   A positive coefficient means a higher value of that feature pushes the
   predicted score up; a negative one pushes it down. The model has no
   intercept term, so the prediction is the weighted sum of the three
   features only.""")

# g. Predict the score for a new user
new_user = np.array([5, 40, 7])
prediction = new_user @ beta
print("\ng. New user:", new_user)
print("   Predicted assistance score:", prediction)
