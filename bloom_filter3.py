#!/usr/bin/env python3
"""Bloom filter with optimal parameters. Zero dependencies."""
import math, hashlib, sys

class BloomFilter:
    def __init__(self, expected_items=1000, fp_rate=0.01):
        self.n = expected_items
        self.p = fp_rate
        self.m = self._optimal_size(expected_items, fp_rate)
        self.k = self._optimal_hashes(self.m, expected_items)
        self.bits = [False] * self.m
        self.count = 0

    @staticmethod
    def _optimal_size(n, p):
        return int(-n * math.log(p) / (math.log(2)**2)) + 1

    @staticmethod
    def _optimal_hashes(m, n):
        return max(1, int(m / n * math.log(2)))

    def _hashes(self, item):
        s = str(item).encode()
        h1 = int(hashlib.md5(s).hexdigest(), 16)
        h2 = int(hashlib.sha1(s).hexdigest(), 16)
        return [(h1 + i*h2) % self.m for i in range(self.k)]

    def add(self, item):
        for idx in self._hashes(item):
            self.bits[idx] = True
        self.count += 1

    def __contains__(self, item):
        return all(self.bits[idx] for idx in self._hashes(item))

    def false_positive_rate(self):
        ones = sum(self.bits)
        return (ones / self.m) ** self.k

    def __len__(self):
        return self.count

    def info(self):
        return {"size_bits": self.m, "num_hashes": self.k, "items": self.count,
                "fill_ratio": sum(self.bits)/self.m, "est_fp_rate": self.false_positive_rate()}

if __name__ == "__main__":
    bf = BloomFilter(10000, 0.01)
    for i in range(10000):
        bf.add(f"item_{i}")
    fp = sum(1 for i in range(10000, 20000) if f"item_{i}" in bf)
    print(f"False positives: {fp}/10000 ({fp/100:.2f}%)")
    print(bf.info())
