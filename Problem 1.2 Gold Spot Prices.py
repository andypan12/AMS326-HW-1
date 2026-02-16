# -------------------------------------------------
# Given Data
# -------------------------------------------------

t = [1, 2, 3, 4, 5]
prices = [5015, 5190, 5400, 5396, 4865]

n = 5

# -------------------------------------------------
# Build Vandermonde Matrix
# -------------------------------------------------

A = []
for i in range(n):
    row = [1, t[i], t[i]**2, t[i]**3, t[i]**4]
    A.append(row)

b = prices.copy()

# -------------------------------------------------
# Gaussian Elimination
# -------------------------------------------------

for i in range(n):
    # Make pivot 1
    pivot = A[i][i]
    for j in range(i, n):
        A[i][j] /= pivot
    b[i] /= pivot
    
    # Eliminate below
    for k in range(i+1, n):
        factor = A[k][i]
        for j in range(i, n):
            A[k][j] -= factor * A[i][j]
        b[k] -= factor * b[i]

# Back substitution
coeff = [0]*n
for i in range(n-1, -1, -1):
    coeff[i] = b[i]
    for j in range(i+1, n):
        coeff[i] -= A[i][j] * coeff[j]

# -------------------------------------------------
# Print Results
# -------------------------------------------------

print("----- Part (1): Degree-4 Interpolating Polynomial -----")
print("P(t) = b0 + b1*t + b2*t^2 + b3*t^3 + b4*t^4\n")

for i in range(n):
    print(f"b{i} =", coeff[i])

# Compute P(6)
t_val = 6
P6 = sum(coeff[i]*(t_val**i) for i in range(n))

print("\nP(6) =", P6)


# ==================================================
# (2) Quadratic Least Squares Fit
# Q2(t) = a0 + a1*t + a2*t^2
# ==================================================

n = len(t)

# Compute sums needed for normal equations
sum_x = sum(t)
sum_x2 = sum(x**2 for x in t)
sum_x3 = sum(x**3 for x in t)
sum_x4 = sum(x**4 for x in t)

sum_y = sum(prices)
sum_xy = sum(t[i]*prices[i] for i in range(n))
sum_x2y = sum((t[i]**2)*prices[i] for i in range(n))

# Solve system using Cramer's Rule

# Coefficient matrix determinant
D = (
    n*(sum_x2*sum_x4 - sum_x3**2)
    - sum_x*(sum_x*sum_x4 - sum_x2*sum_x3)
    + sum_x2*(sum_x*sum_x3 - sum_x2**2)
)

# Determinants for a0, a1, a2
D0 = (
    sum_y*(sum_x2*sum_x4 - sum_x3**2)
    - sum_x*(sum_xy*sum_x4 - sum_x3*sum_x2y)
    + sum_x2*(sum_xy*sum_x3 - sum_x2*sum_x2y)
)

D1 = (
    n*(sum_xy*sum_x4 - sum_x3*sum_x2y)
    - sum_y*(sum_x*sum_x4 - sum_x2*sum_x3)
    + sum_x2*(sum_x*sum_x2y - sum_xy*sum_x2)
)

D2 = (
    n*(sum_x2*sum_x2y - sum_xy*sum_x3)
    - sum_x*(sum_x*sum_x2y - sum_xy*sum_x2)
    + sum_y*(sum_x*sum_x3 - sum_x2**2)
)

a0 = D0 / D
a1 = D1 / D
a2 = D2 / D

print("\n----- Part (2): Quadratic Least Squares Fit -----")
print("a0 =", a0)
print("a1 =", a1)
print("a2 =", a2)

Q2_6 = a0 + a1*6 + a2*(6**2)
print("\nQ2(6) =", Q2_6)
