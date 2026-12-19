import math

s = 1 / math.sqrt(6)

def C2(k):
    return s**(k+1) - (s+1)**(k+1) + (k+1)*(s+0.5)

print("LEMMA 3.2(2): NUMERICAL COEFFICIENT CHECK")
for k in range(3, 13):
    value = C2(k)
    bound = -(k-2)*(k-3)/12
    assert value < bound + 1e-12
    assert value < 0
    print(f"k={k:2d}: C2(k)={value:.12e}, upper bound={bound:.12e} PASS")

print("PASS: sampled coefficients are negative.")
print("The analytical binomial argument in lemma_3_2_part_2.md proves the result for every integer k >= 3.")
