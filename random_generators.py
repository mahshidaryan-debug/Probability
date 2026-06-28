# random_generators.py
# Phase 0 - Random Number Generators

import time
import math


# -----------------------------
# Base Class (for structure)
# -----------------------------
class RandomGenerator:
    def random(self):
        pass


# -----------------------------
# LCG Generator
# -----------------------------
class LCG(RandomGenerator):

    def __init__(self):
        # گرفتن seed از زمان سیستم (میکروثانیه)
        self.mod = 2**31 - 1
        self.a = 48271

        self.state = int(time.time() * 1000000) % self.mod

        # جلوگیری از صفر شدن state
        if self.state == 0:
            self.state = 123456789

    def random(self):
        # فرمول LCG
        self.state = (self.a * self.state) % self.mod

        # نگاشت به بازه [0,1)
        return self.state / self.mod


# -----------------------------
# Xorshift 32-bit Generator
# -----------------------------
class XorShift32(RandomGenerator):

    def __init__(self):
        # seed از زمان
        self.state = int(time.time() * 1000000)

        # جلوگیری از صفر
        if self.state == 0:
            self.state = 2463534242

        # محدود به 32 بیت
        self.state = self.state & 0xffffffff

    def random(self):

        x = self.state

        # عملیات XORSHIFT
        x ^= (x << 13) & 0xffffffff
        x ^= (x >> 17) & 0xffffffff
        x ^= (x << 5) & 0xffffffff

        self.state = x & 0xffffffff

        # تبدیل به [0,1)
        return self.state / 0xffffffff


# -----------------------------
# Speed Test Function
# -----------------------------
def speed_test(generator, n=1000000):
    start = time.time()

    s = 0
    for _ in range(n):
        s += generator.random()

    end = time.time()

    return end - start


# -----------------------------
# Comparison
# -----------------------------
def compare_generators():
    print("Testing LCG...")
    lcg = LCG()
    t1 = speed_test(lcg)

    print("Testing XorShift...")
    xor = XorShift32()
    t2 = speed_test(xor)

    print("\n--- Results ---")
    print("LCG Time:", t1)
    print("XorShift Time:", t2)

    if t1 < t2:
        print("LCG is faster")
    else:
        print("XorShift is faster")


# -----------------------------
# Run test
# -----------------------------
if __name__ == "__main__":
    compare_generators()