import math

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
# Secant Method
# -----------------------------
def secant(x0, x1, tol=5e-5, max_iter=100):
    reset_flops()

    f0 = f(x0)
    f1 = f(x1)

    print("Iter |     x_k        |     f(x_k)")
    print("----------------------------------------")
    print(f"{0:4d} | {x0:12.8f} | {f0: .8f}")
    print(f"{1:4d} | {x1:12.8f} | {f1: .8f}")

    for k in range(1, max_iter):

        if abs(f1) < tol:
            return x1, k, FLOPS

        # numerator: f1*(x1 - x0)
        diff_x = x1 - x0
        add_flops(1)

        num = f1 * diff_x
        add_flops(1)

        # denominator: f1 - f0
        denom = f1 - f0
        add_flops(1)

        # division
        ratio = num / denom
        add_flops(7)

        # update
        x2 = x1 - ratio
        add_flops(1)

        f2 = f(x2)

        print(f"{k+1:4d} | {x2:12.8f} | {f2: .8f}")

        # shift variables
        x0, x1 = x1, x2
        f0, f1 = f1, f2

    return x1, max_iter, FLOPS


# -----------------------------
# Run Secant Method
# -----------------------------
root, iters, flops = secant(-1, 1)

print("\nFinal Approximation:", root)
print("Iterations:", iters)
print("Total FLOPs:", flops)
