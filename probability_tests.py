# probability_tests.py
# Phase 3 - Probability Theorems Verification

import math
from statistics import mean


# -----------------------------
# Memoryless Property Test
# -----------------------------
def memoryless_test(data, s, t):
    """
    Approximates:
    P(X > s + t | X > s) ≈ P(X > t)
    """

    def prob_greater(x):
        count = 0
        for value in data:
            if value > x:
                count += 1
        return count / len(data)

    p_s = prob_greater(s)
    p_s_t = prob_greater(s + t)
    p_t = prob_greater(t)

    if p_s == 0:
        return None

    left_side = p_s_t / p_s
    right_side = p_t

    error = abs(left_side - right_side)

    print("\n--- Memoryless Test ---")
    print("P(X > s+t | X > s):", left_side)
    print("P(X > t):", right_side)
    print("Absolute Error:", error)


# -----------------------------
# Binomial ~ Normal Approximation
# -----------------------------
def binomial_vs_normal(data, n, p, a, b):
    """
    Compare Binomial with Normal approximation
    """

    # empirical probability
    count = 0
    for x in data:
        if a <= x <= b:
            count += 1

    emp_prob = count / len(data)

    # theoretical normal approx
    mu = n * p
    sigma = math.sqrt(n * p * (1 - p))

    # continuity correction
    a_c = a - 0.5
    b_c = b + 0.5

    def normal_cdf(x):
        z = (x - mu) / sigma
        return 0.5 * (1 + math.erf(z / math.sqrt(2)))

    theo_prob = normal_cdf(b_c) - normal_cdf(a_c)

    error = abs(emp_prob - theo_prob)

    print("\n--- Binomial vs Normal ---")
    print("Empirical Probability:", emp_prob)
    print("Theoretical (Normal):", theo_prob)
    print("Error:", error)


# -----------------------------
# Poisson ~ Normal Approximation
# -----------------------------
def poisson_vs_normal(data, lam, a, b):
    """
    Compare Poisson with Normal approximation
    """

    # empirical probability
    count = 0
    for x in data:
        if a <= x <= b:
            count += 1

    emp_prob = count / len(data)

    mu = lam
    sigma = math.sqrt(lam)

    a_c = a - 0.5
    b_c = b + 0.5

    def normal_cdf(x):
        z = (x - mu) / sigma
        return 0.5 * (1 + math.erf(z / math.sqrt(2)))

    theo_prob = normal_cdf(b_c) - normal_cdf(a_c)

    error = abs(emp_prob - theo_prob)

    print("\n--- Poisson vs Normal ---")
    print("Empirical Probability:", emp_prob)
    print("Theoretical (Normal):", theo_prob)
    print("Error:", error)