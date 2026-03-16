#!/usr/bin/env python3
"""Cuckoo hashing — O(1) worst-case lookups with two hash tables."""
class CuckooHash:
    def __init__(self,size=16):
        self.size=size;self.t1=[None]*size;self.t2=[None]*size
    def _h1(self,key): return hash(key)%self.size
    def _h2(self,key): return hash(key*2654435761)%self.size
    def lookup(self,key):
        if self.t1[self._h1(key)]==key or self.t2[self._h2(key)]==key: return True
        return False
    def insert(self,key):
        if self.lookup(key): return
        for _ in range(self.size):
            idx=self._h1(key)
            if self.t1[idx] is None: self.t1[idx]=key;return
            key,self.t1[idx]=self.t1[idx],key
            idx=self._h2(key)
            if self.t2[idx] is None: self.t2[idx]=key;return
            key,self.t2[idx]=self.t2[idx],key
        # Rehash needed (simplified: just grow)
        self._rehash();self.insert(key)
    def _rehash(self):
        old1,old2=self.t1,self.t2;self.size*=2
        self.t1=[None]*self.size;self.t2=[None]*self.size
        for t in [old1,old2]:
            for k in t:
                if k is not None: self.insert(k)
def main():
    ch=CuckooHash()
    for i in range(10): ch.insert(i)
    print(f"5 in table: {ch.lookup(5)}, 20 in table: {ch.lookup(20)}")
if __name__=="__main__":main()
