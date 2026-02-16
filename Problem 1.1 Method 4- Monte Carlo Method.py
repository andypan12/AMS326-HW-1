import math
import random

# -----------------------------
# Global FLOP counter
# -----------------------------
FLOPS = 0

def reset_flops():
    global FLOPS
    FLOPS = 0

def add_flops(n):
    global FLOPS
    FLOPS += n


# -----------------------------
# Function f(x) with FLOP counting
# -----------------------------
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

    # exp_term - x^3
    result = exp_term - x3
    add_flops(1)

    # subtract cosine
    result = result - cos_term
    add_flops(1)

    return result


# -----------------------------
# Monte Carlo Root Search
# -----------------------------
def monte_carlo_root(a, b, tol=5e-5, max_samples=100000):
    reset_flops()

    best_x = None
    best_val = float('inf')

    print("Sample |    x_sample    |   f(x_sample)")
    print("------------------------------------------")

    for i in range(1, max_samples + 1):

        # Generate random number in [a,b]
        r = random.random()
        add_flops(7)  # treat random() like transcendental

        x = a + (b - a) * r
        add_flops(2)  # subtraction + multiplication
        add_flops(1)  # addition

        fx = f(x)

        print(f"{i:6d} | {x:14.10f} | {fx: .8f}")

        if abs(fx) < abs(best_val):
            best_x = x
            best_val = fx

        if abs(fx) < tol:
            return x, i, FLOPS

    return best_x, max_samples, FLOPS


# -----------------------------
# Run Monte Carlo Method
# -----------------------------
root, samples, flops = monte_carlo_root(0.3, 0.7)

print("\nBest Approximation:", root)
print("f(root) =", f(root))
print("Samples used:", samples)
print("Total FLOPs:", flops)
