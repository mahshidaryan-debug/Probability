# Probability Project

## Overview

This project implements a complete probabilistic simulation framework from scratch using Python. The system includes custom pseudo-random number generators, probability distributions, statistical analysis, and experimental verification of probability theorems without relying on external statistical libraries.

---

## Features

- Custom pseudo-random number generators
- Linear Congruential Generator (LCG)
- 32-bit Xorshift Generator
- Performance comparison of random generators
- Object-Oriented implementation
- Bernoulli Distribution
- Binomial Distribution
- Geometric Distribution
- Poisson Distribution
- Exponential Distribution
- Normal Distribution (Box-Muller Transform)
- Empirical mean and variance calculation
- Error analysis against theoretical values
- Memoryless property verification
- Binomial to Normal approximation
- Poisson to Normal approximation
- Interactive command-line interface

---

## Project Phases

### Phase 0 – Random Number Generation

- Linear Congruential Generator (LCG)
- 32-bit Xorshift Generator
- Performance comparison by generating one million random numbers

### Phase 1 – Probability Distributions

#### Discrete Distributions

- Bernoulli
- Binomial
- Geometric
- Poisson

#### Continuous Distributions

- Exponential
- Normal (Box-Muller Transform)

Each distribution provides a `generate_sample()` method.

### Phase 2 – Statistical Analysis

The program computes:

- Empirical Mean
- Empirical Variance
- Theoretical Mean
- Theoretical Variance
- Absolute Percentage Error

### Phase 3 – Experimental Verification

- Memoryless Property
- Binomial to Normal Approximation
- Poisson to Normal Approximation

---

## Technologies

- Python 3
- math
- time

---

## How to Run

```bash
python main.py
```

---

## Output

The program displays:

- Empirical Mean
- Empirical Variance
- Theoretical Mean
- Theoretical Variance
- Percentage Error
- Random Generator Performance
- Probability Theorem Verification Results

---

## License

This project was developed for educational purposes.