from bloom_filter3 import BloomFilter
bf = BloomFilter(1000, 0.01)
for i in range(1000): bf.add(f"item_{i}")
assert all(f"item_{i}" in bf for i in range(1000))
fp = sum(1 for i in range(1000, 2000) if f"item_{i}" in bf)
assert fp < 50, f"Too many false positives: {fp}"
print("Bloom filter tests passed")