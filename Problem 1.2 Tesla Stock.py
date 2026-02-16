# -------------------------------------------------
# Tesla 10-session stock data
# -------------------------------------------------

t = list(range(1, 11))

prices = [
    410.50, 415.80, 422.30, 428.15, 432.60,
    435.20, 430.90, 431.46, 416.56, 430.41
]

n = len(t)

# -------------------------------------------------
# Compute required summations for normal equations
# -------------------------------------------------

sum_x  = sum(t)
sum_x2 = sum(x**2 for x in t)
sum_x3 = sum(x**3 for x in t)
sum_x4 = sum(x**4 for x in t)
sum_x5 = sum(x**5 for x in t)
sum_x6 = sum(x**6 for x in t)

sum_y   = sum(prices)
sum_xy  = sum(t[i]*prices[i] for i in range(n))
sum_x2y = sum((t[i]**2)*prices[i] for i in range(n))
sum_x3y = sum((t[i]**3)*prices[i] for i in range(n))

# -------------------------------------------------
# Build normal equation system (4x4)
# -------------------------------------------------

A = [
    [n,      sum_x,  sum_x2, sum_x3],
    [sum_x,  sum_x2, sum_x3, sum_x4],
    [sum_x2, sum_x3, sum_x4, sum_x5],
    [sum_x3, sum_x4, sum_x5, sum_x6]
]

b = [sum_y, sum_xy, sum_x2y, sum_x3y]

# -------------------------------------------------
# Gaussian Elimination
# -------------------------------------------------

for i in range(4):
    pivot = A[i][i]
    
    for j in range(i, 4):
        A[i][j] /= pivot
    b[i] /= pivot
    
    for k in range(i+1, 4):
        factor = A[k][i]
        for j in range(i, 4):
            A[k][j] -= factor * A[i][j]
        b[k] -= factor * b[i]

# Back substitution
coeff = [0]*4
for i in range(3, -1, -1):
    coeff[i] = b[i]
    for j in range(i+1, 4):
        coeff[i] -= A[i][j] * coeff[j]

# -------------------------------------------------
# Print cubic polynomial
# -------------------------------------------------

print("----- Cubic Least Squares Fit -----")
print("P3(t) = a0 + a1*t + a2*t^2 + a3*t^3\n")

for i in range(4):
    print(f"a{i} =", coeff[i])

# Example prediction for next session (t = 11)
t_val = 11
P11 = sum(coeff[i]*(t_val**i) for i in range(4))

print("\nPredicted price at t=11:", P11)
