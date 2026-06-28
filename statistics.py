# statistics.py
# Phase 2 - Statistical Analysis

import math


# -----------------------------
# Empirical Mean
# -----------------------------
def empirical_mean(data):
    total = 0

    for x in data:
        total += x

    return total / len(data)


# -----------------------------
# Empirical Variance (Bessel correction)
# -----------------------------
def empirical_variance(data):
    mean = empirical_mean(data)

    total = 0

    for x in data:
        total += (x - mean) ** 2

    return total / (len(data) - 1)


# -----------------------------
# Theoretical Error (%)
# -----------------------------
def error_percentage(theoretical, empirical):
    return abs(theoretical - empirical) / abs(theoretical) * 100


# -----------------------------
# Helper: Print Statistics Report
# -----------------------------
def print_stats(data, theoretical_mean, theoretical_var):

    mean_emp = empirical_mean(data)
    var_emp = empirical_variance(data)

    print("\n----- STATISTICS REPORT -----")

    print("Empirical Mean:", mean_emp)
    print("Theoretical Mean:", theoretical_mean)
    print("Mean Error %:", error_percentage(theoretical_mean, mean_emp))

    print("\nEmpirical Variance:", var_emp)
    print("Theoretical Variance:", theoretical_var)
    print("Variance Error %:", error_percentage(theoretical_var, var_emp))

    print("-----------------------------\n")