#!/usr/bin/env python3
"""bloom_filter3 - Counting Bloom filter with delete support."""
import sys,hashlib,math
class CountingBloom:
    def __init__(s,n=1000,fp=0.01):
        s.m=int(-n*math.log(fp)/(math.log(2)**2));s.k=max(1,int(s.m/n*math.log(2)));s.counts=[0]*s.m
    def _hashes(s,item):
        for i in range(s.k):yield int(hashlib.sha256(f"{item}:{i}".encode()).hexdigest(),16)%s.m
    def add(s,item):
        for h in s._hashes(item):s.counts[h]+=1
    def remove(s,item):
        if not s.check(item):return False
        for h in s._hashes(item):s.counts[h]=max(0,s.counts[h]-1)
        return True
    def check(s,item):return all(s.counts[h]>0 for h in s._hashes(item))
    def count_estimate(s,item):return min(s.counts[h] for h in s._hashes(item))
if __name__=="__main__":
    cb=CountingBloom(1000,0.01)
    items=["apple","banana","cherry","date"]
    for i in items:cb.add(i)
    for i in items+["fig"]:print(f"  {i}: {'yes' if cb.check(i) else 'no'}")
    cb.remove("banana");print("After removing banana:")
    for i in items:print(f"  {i}: {'yes' if cb.check(i) else 'no'}")
