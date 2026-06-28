# distributions.py
# Phase 1 - Probability Distributions

import math


# -----------------------------
# Bernoulli Distribution
# -----------------------------
class Bernoulli:

    def __init__(self, generator, p):
        self.generator = generator
        self.p = p

    def generate_sample(self):
        u = self.generator.random()

        if u < self.p:
            return 1
        else:
            return 0


# -----------------------------
# Binomial Distribution
# -----------------------------
class Binomial:

    def __init__(self, generator, n, p):
        self.generator = generator
        self.n = n
        self.p = p

    def generate_sample(self):
        count = 0

        for _ in range(self.n):
            u = self.generator.random()
            if u < self.p:
                count += 1

        return count


# -----------------------------
# Geometric Distribution
# -----------------------------
class Geometric:

    def __init__(self, generator, p):
        self.generator = generator
        self.p = p

    def generate_sample(self):
        count = 1

        while True:
            u = self.generator.random()

            if u < self.p:
                return count

            count += 1


# -----------------------------
# Poisson Distribution
# (Knuth Algorithm)
# -----------------------------
class Poisson:

    def __init__(self, generator, lam):
        self.generator = generator
        self.lam = lam

    def generate_sample(self):

        L = math.exp(-self.lam)
        k = 0
        p = 1

        while p > L:
            k += 1
            u = self.generator.random()
            p *= u

        return k - 1


# -----------------------------
# Exponential Distribution
# -----------------------------
class Exponential:

    def __init__(self, generator, lam):
        self.generator = generator
        self.lam = lam

    def generate_sample(self):

        u = self.generator.random()

        # inverse transform
        return -math.log(1 - u) / self.lam


# -----------------------------
# Normal Distribution (Box-Muller)
# -----------------------------
class Normal:

    def __init__(self, generator, mu, sigma):
        self.generator = generator
        self.mu = mu
        self.sigma = sigma
        self.has_spare = False
        self.spare = 0

    def generate_sample(self):

        # چون Box-Muller دو عدد تولید می‌کند
        if self.has_spare:
            self.has_spare = False
            return self.spare * self.sigma + self.mu

        u1 = self.generator.random()
        u2 = self.generator.random()

        z0 = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
        z1 = math.sqrt(-2 * math.log(u1)) * math.sin(2 * math.pi * u2)

        self.spare = z1
        self.has_spare = True

        return z0 * self.sigma + self.mu