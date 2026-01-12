**Question:** Does $k(p)$ have to be less than 0 to get underdominant internal equilibria, or quasiperiodic cycle?

**Hypothesis:** Maybe, but no analytical reason why.

**Approach:** Simulate the system with varying parameters to try to get lucky and find one with $k(p)>0$ (existence proof). If that fails, then try to do analysis. 

It seems k doesn't have to be negative at the equilibrium, even with underdominance.

```
k = lambda p: p - 0.95

c = lambda s: -s

d = lambda s: -0.5

b3 = 0.87
b2 = .55
b1 = .55
b0 = 0
```

![[Pasted image 20251103151601.png]]
s: 0.486309, p: 0.973347
c: -0.48630851, d: -0.50000000
k: 0.023347

In my system, though, it is definitely easier to find equilibria with $k < 0$.

**Next Steps:** Continue varying functions and flipping signs of $c(s)$ and $k(p)$ to see what holds.