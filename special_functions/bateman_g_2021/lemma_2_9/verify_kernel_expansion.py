import sympy as sp

t = sp.symbols("t")

kernel = 2 / (1 + sp.exp(-t))

print("Taylor expansion of 2/(1+exp(-t)):")
print(sp.series(kernel, t, 0, 12))

print("\nTaylor expansion of 2*t/(1+exp(-t)):")
print(sp.series(t * kernel, t, 0, 12))
