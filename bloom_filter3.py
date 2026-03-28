#!/usr/bin/env python3
"""Bloom Filter variants (standard, counting, cuckoo) — zero-dep."""
import hashlib, math

class BloomFilter:
    def __init__(self, capacity=1000, fp_rate=0.01):
        self.size=int(-capacity*math.log(fp_rate)/(math.log(2)**2))
        self.k=int(self.size/capacity*math.log(2))
        self.bits=[False]*self.size; self.count=0
    def _hashes(self, item):
        h1=int(hashlib.md5(str(item).encode()).hexdigest(),16)
        h2=int(hashlib.sha1(str(item).encode()).hexdigest(),16)
        return [(h1+i*h2)%self.size for i in range(self.k)]
    def add(self, item):
        for h in self._hashes(item): self.bits[h]=True
        self.count+=1
    def contains(self, item):
        return all(self.bits[h] for h in self._hashes(item))

class CountingBloom:
    def __init__(self, capacity=1000, fp_rate=0.01):
        self.size=int(-capacity*math.log(fp_rate)/(math.log(2)**2))
        self.k=int(self.size/capacity*math.log(2))
        self.counters=[0]*self.size
    def _hashes(self, item):
        h1=int(hashlib.md5(str(item).encode()).hexdigest(),16)
        h2=int(hashlib.sha1(str(item).encode()).hexdigest(),16)
        return [(h1+i*h2)%self.size for i in range(self.k)]
    def add(self, item):
        for h in self._hashes(item): self.counters[h]+=1
    def remove(self, item):
        if self.contains(item):
            for h in self._hashes(item): self.counters[h]=max(0,self.counters[h]-1)
    def contains(self, item):
        return all(self.counters[h]>0 for h in self._hashes(item))

if __name__=="__main__":
    bf=BloomFilter(1000,0.01)
    for i in range(500): bf.add(f"item_{i}")
    tp=sum(bf.contains(f"item_{i}") for i in range(500))
    fp=sum(bf.contains(f"other_{i}") for i in range(500))
    print(f"Standard Bloom: {tp}/500 true pos, {fp}/500 false pos ({fp/500:.1%} FP rate)")
    print(f"  Size: {bf.size} bits, {bf.k} hash functions")
    cb=CountingBloom(1000,0.01)
    for i in range(100): cb.add(f"item_{i}")
    cb.remove("item_50")
    print(f"Counting Bloom: item_50 present={cb.contains('item_50')}, item_0={cb.contains('item_0')}")
