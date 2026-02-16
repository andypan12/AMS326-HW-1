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
# f(x) with FLOP counting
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
# f'(x) with FLOP counting
# f'(x) = -4x^3 e^(-x^4) - 3x^2 - 2x sin(1-x^2)
# -----------------------------
def df(x):
    # x^2
    x2 = x * x
    add_flops(1)

    # x^3
    x3 = x2 * x
    add_flops(1)

    # x^4
    x4 = x3 * x
    add_flops(1)

    # exp(-x^4)
    neg_x4 = -1 * x4
    add_flops(1)
    exp_term = math.exp(neg_x4)
    add_flops(7)

    # -4x^3 * exp(...)
    term1 = -4 * x3
    add_flops(1)
    term1 = term1 * exp_term
    add_flops(1)

    # -3x^2
    term2 = -3 * x2
    add_flops(1)

    # 1 - x^2
    inner = 1 - x2
    add_flops(1)

    # sin(1 - x^2)
    sin_term = math.sin(inner)
    add_flops(7)

    # -2x sin(...)
    term3 = -2 * x
    add_flops(1)
    term3 = term3 * sin_term
    add_flops(1)

    # combine terms
    result = term1 + term2
    add_flops(1)
    result = result + term3
    add_flops(1)

    return result


# -----------------------------
# Newton's Method
# -----------------------------
def newton(x0, tol=5e-5, max_iter=100):
    reset_flops()
    
    x = x0
    print("Iter |    x_k        |   f(x_k)")
    print("-----------------------------------")
    
    for k in range(max_iter):
        fx = f(x)
        print(f"{k:4d} | {x:12.8f} | {fx: .8f}")
        
        if abs(fx) < tol:
            return x, k, FLOPS
        
        dfx = df(x)
        
        # Newton update: x - f(x)/f'(x)
        ratio = fx / dfx
        add_flops(7)      # division
        
        x = x - ratio
        add_flops(1)      # subtraction
    
    return x, max_iter, FLOPS


# -----------------------------
# Run Newton's Method
# -----------------------------
root, iters, flops = newton(0.1111)

print("\nFinal Approximation:", root)
print("Iterations:", iters)
print("Total FLOPs:", flops)
