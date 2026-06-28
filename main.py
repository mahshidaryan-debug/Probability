# main.py
# Final Project Runner

from random_generators import LCG, XorShift32
import distributions as dist
import statistics as stats
import probability_tests as tests


# -----------------------------
# Helper: choose generator
# -----------------------------
def choose_generator():
    print("\nChoose Random Generator:")
    print("1 - LCG")
    print("2 - XorShift")

    choice = input("Enter choice: ")

    if choice == "1":
        return LCG()
    else:
        return XorShift32()


# -----------------------------
# Generate samples
# -----------------------------
def generate_data(generator, distribution, M):
    data = []

    for _ in range(M):
        data.append(distribution.generate_sample())

    return data


# -----------------------------
# Main Menu
# -----------------------------
def main():

    print("\n===== Probability Project =====")

    generator = choose_generator()

    print("\nChoose Distribution:")
    print("1 - Bernoulli")
    print("2 - Binomial")
    print("3 - Geometric")
    print("4 - Poisson")
    print("5 - Exponential")
    print("6 - Normal")

    choice = input("Enter choice: ")

    M = int(input("Enter number of samples (M): "))

    # -------------------------
    # Bernoulli
    # -------------------------
    if choice == "1":
        p = float(input("Enter p: "))
        model = dist.Bernoulli(generator, p)
        data = generate_data(generator, model, M)

        print("\n--- Results ---")
        stats.summary("Bernoulli", data, p, p * (1 - p))


    # -------------------------
    # Binomial
    # -------------------------
    elif choice == "2":
        n = int(input("Enter n: "))
        p = float(input("Enter p: "))

        model = dist.Binomial(generator, n, p)
        data = generate_data(generator, model, M)

        print("\n--- Results ---")
        stats.summary("Binomial", data, n * p, n * p * (1 - p))


    # -------------------------
    # Geometric
    # -------------------------
    elif choice == "3":
        p = float(input("Enter p: "))

        model = dist.Geometric(generator, p)
        data = generate_data(generator, model, M)

        print("\n--- Results ---")
        stats.summary("Geometric", data)


    # -------------------------
    # Poisson
    # -------------------------
    elif choice == "4":
        lam = float(input("Enter lambda: "))

        model = dist.Poisson(generator, lam)
        data = generate_data(generator, model, M)

        print("\n--- Results ---")
        stats.summary("Poisson", data, lam, lam)


    # -------------------------
    # Exponential
    # -------------------------
    elif choice == "5":
        lam = float(input("Enter lambda: "))

        model = dist.Exponential(generator, lam)
        data = generate_data(generator, model, M)

        print("\n--- Results ---")
        stats.summary("Exponential", data, 1 / lam, 1 / (lam ** 2))


    # -------------------------
    # Normal
    # -------------------------
    elif choice == "6":
        mu = float(input("Enter mu: "))
        sigma = float(input("Enter sigma: "))

        model = dist.Normal(generator, mu, sigma)
        data = generate_data(generator, model, M)

        print("\n--- Results ---")
        stats.summary("Normal", data, mu, sigma ** 2)


    else:
        print("Invalid choice!")
        return

    print("\nSimulation completed.")


# -----------------------------
# Run program
# -----------------------------
if __name__ == "__main__":
    main()