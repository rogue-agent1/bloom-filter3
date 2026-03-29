#!/usr/bin/env python3
"""bloom_filter3 - Probabilistic membership test."""
import sys, argparse, json, math, hashlib

class BloomFilter:
    def __init__(self, expected_items, fp_rate=0.01):
        self.n = expected_items
        self.fp_rate = fp_rate
        self.m = max(1, int(-expected_items * math.log(fp_rate) / (math.log(2)**2)))
        self.k = max(1, int((self.m / expected_items) * math.log(2)))
        self.bits = bytearray((self.m + 7) // 8)
        self.count = 0
    def _hashes(self, item):
        h1 = int(hashlib.md5(item.encode()).hexdigest(), 16)
        h2 = int(hashlib.sha1(item.encode()).hexdigest(), 16)
        return [(h1 + i * h2) % self.m for i in range(self.k)]
    def add(self, item):
        for pos in self._hashes(item):
            self.bits[pos // 8] |= 1 << (pos % 8)
        self.count += 1
    def check(self, item):
        return all(self.bits[pos // 8] & (1 << (pos % 8)) for pos in self._hashes(item))

def main():
    p = argparse.ArgumentParser(description="Bloom filter CLI")
    p.add_argument("--add", nargs="+", help="Items to add")
    p.add_argument("--check", nargs="+", help="Items to check")
    p.add_argument("--capacity", type=int, default=1000)
    p.add_argument("--fp-rate", type=float, default=0.01)
    args = p.parse_args()
    bf = BloomFilter(args.capacity, args.fp_rate)
    if args.add:
        for item in args.add: bf.add(item)
    results = {}
    if args.check:
        for item in args.check: results[item] = bf.check(item)
    print(json.dumps({"capacity": args.capacity, "fp_rate": args.fp_rate, "bits": bf.m, "hashes": bf.k, "added": bf.count, "checks": results}, indent=2))

if __name__ == "__main__":
    main()
