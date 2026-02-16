import math

# --------------------------------
# Global FLOP counter
# --------------------------------
FLOPS = 0

def reset_flops():
    global FLOPS
    FLOPS = 0

def add_flops(n):
    global FLOPS
    FLOPS += n


# --------------------------------
# Function definition with FLOPs
# f(x) = e^(-x^4) - x^3 - cos(1 - x^2)
# --------------------------------
def f(x):
    # x^2
    x2 = x * x
    add_flops(1)

    # x^3
    x3 = x2 * x
    add_flops(1)

    # x^4
    x4 = x3 * x
    add_flops(1)

    # -x^4
    neg_x4 = -1 * x4
    add_flops(1)

    # exp(-x^4)
    exp_term = math.exp(neg_x4)
    add_flops(7)

    # 1 - x^2
    inner = 1 - x2
    add_flops(1)

    # cos(1 - x^2)
    cos_term = math.cos(inner)
    add_flops(7)

    # Combine terms
    result = exp_term - x3
    add_flops(1)

    result = result - cos_term
    add_flops(1)

    return result


# --------------------------------
# Bisection Method
# --------------------------------
def bisection(a, b, tol=5e-5, max_iter=100):
    reset_flops()

    fa = f(a)
    fb = f(b)

    # Check initial bracketing
    add_flops(1)  # multiplication
    if fa * fb > 0:
        raise ValueError("Root not bracketed.")

    print("Iter |      a        |      b        |      c        |    f(c)")
    print("-------------------------------------------------------------------")

    for k in range(1, max_iter + 1):

        # Midpoint
        c = a + b
        add_flops(1)      # addition

        c = c / 2
        add_flops(7)      # division

        fc = f(c)

        print(f"{k:4d} | {a:12.8f} | {b:12.8f} | {c:12.8f} | {fc: .8f}")

        if abs(fc) < tol:
            return c, k, FLOPS

        # Decide subinterval
        add_flops(1)      # multiplication
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    return c, max_iter, FLOPS


# --------------------------------
# Run Method
# --------------------------------
root, iterations, flops = bisection(-1, 1)

print("\nFinal Root Approximation:", root)
print("Iterations:", iterations)
print("Total FLOPs:", flops)
