#!/usr/bin/env python3
"""Counting Bloom filter with remove support + optimal parameter calculation.

One file. Zero deps. Does one thing well.
"""
import hashlib, math, struct, sys

class CountingBloomFilter:
    def __init__(self, expected_items=1000, fp_rate=0.01, counter_bits=4):
        self.n = expected_items
        self.fp = fp_rate
        self.m = int(-expected_items * math.log(fp_rate) / (math.log(2) ** 2))
        self.k = max(1, int((self.m / expected_items) * math.log(2)))
        self.max_count = (1 << counter_bits) - 1
        self.counters = [0] * self.m
        self.count = 0

    def _hashes(self, item):
        if isinstance(item, str): item = item.encode()
        h = hashlib.sha256(item).digest()
        h1 = struct.unpack_from('<Q', h, 0)[0]
        h2 = struct.unpack_from('<Q', h, 8)[0]
        return [(h1 + i * h2) % self.m for i in range(self.k)]

    def add(self, item):
        for idx in self._hashes(item):
            if self.counters[idx] < self.max_count:
                self.counters[idx] += 1
        self.count += 1

    def __contains__(self, item):
        return all(self.counters[idx] > 0 for idx in self._hashes(item))

    def remove(self, item):
        if item not in self: return False
        for idx in self._hashes(item):
            if self.counters[idx] > 0:
                self.counters[idx] -= 1
        self.count -= 1
        return True

    def __len__(self): return self.count

    def info(self):
        return f"m={self.m} bits, k={self.k} hashes, n={self.count}/{self.n}, target FP={self.fp*100:.2f}%"

def main():
    bf = CountingBloomFilter(expected_items=10000, fp_rate=0.001)
    print(f"Filter: {bf.info()}")
    for i in range(5000): bf.add(f"item-{i}")
    print(f"After 5000 inserts: {bf.info()}")
    fp = sum(1 for i in range(10000) if f"miss-{i}" in bf)
    print(f"False positives: {fp}/10000 ({fp/100:.2f}%)")
    bf.remove("item-0")
    print(f"'item-0' after remove: {'item-0' in bf}")
    print(f"'item-1' still present: {'item-1' in bf}")

if __name__ == "__main__":
    main()
