from sympy import symbols, prod

def qap(inputs):
    """
    QAP: Polynomial representation of the constraint x1 * x2 * ... * xn = 1
    Returns True if constraint is satisfied.
    """
    n = len(inputs)
    x = symbols('x1:%d' % (n+1))
    poly = prod(xi for xi in x) - 1 # Represents the polynomial P(x) = x1*x2*...*xn - 1
    subs = {xi: inputs[i] for i, xi in enumerate(x)}
    # For QAP, we are checking if the polynomial evaluates to zero at the given inputs
    return poly.subs(subs) == 0

if __name__ == "__main__":
    inputs = [1, 1, 1]
    print("QAP satisfied:", qap(inputs))
    inputs = [1, 0, 1]
    print("QAP satisfied:", qap(inputs))
