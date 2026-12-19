from fractions import Fraction as F
import sympy as sp

u = sp.symbols("u")
P = u**3 - 21*u - 182
a_s = (u - 5) / 9
b_s = a_s + 1
c_s = (u**2 + 2*u - 35) / 54
r1_s = (b_s - c_s) / (a_s + 2)
r2_s = (a_s + 2 - c_s) / (a_s + 2)

def C1_s(k):
    return 2 - b_s/c_s + (b_s/c_s)*(r1_s**k + r2_s**k)

def N_s(k):
    return sp.factor((a_s + 2)**k*C1_s(k)
                     - (b_s/c_s)*(a_s + 1)**k
                     - sp.Rational(2**(k+1), k+1))

expected = [
    sp.Integer(0), sp.Integer(0),
    P/243,
    -(u**2 - 10*u - 218)*P/13122,
    -(35*u**2 + 190*u - 1123)/2430,
    -(167*u**2 + 382*u - 3871)/1458,
    -(19915*u**2 + 14798*u - 329243)/40824,
]
print("EXACT SYMBOLIC REDUCTION")
for k in range(7):
    num, _ = sp.fraction(sp.factor(N_s(k) - expected[k]))
    assert sp.rem(num, P, u) == 0, f"Reduction failed for k={k}"
    print(f"k={k}: PASS")

def I(x): return (F(x), F(x))
def add(x,y): return (x[0]+y[0], x[1]+y[1])
def neg(x): return (-x[1],-x[0])
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    z=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]]
    return min(z),max(z)
def div(x,y):
    assert y[0]>0 or y[1]<0
    return mul(x,(1/y[1],1/y[0]))
def power(x,n):
    z=I(1)
    for _ in range(n): z=mul(z,x)
    return z
def show(name,x):
    print(f"{name}: [{float(x[0]):.12f}, {float(x[1]):.12f}]")

lo,hi=F(172,25),F(689,100)
def p(x): return x**3-21*x-182
assert p(lo)==-F(12802,15625)
assert p(hi)==F(392769,1000000)
assert 3*lo**2-21>0
uI=(lo,hi)
a=div(sub(uI,I(5)),I(9))
b=add(a,I(1))
c=div(add(add(power(uI,2),mul(I(2),uI)),I(-35)),I(54))
r1=div(sub(b,c),add(a,I(2)))
r2=div(sub(sub(a,I(-2)),c),add(a,I(2)))
bc=div(b,c)
C17=add(sub(I(2),bc),mul(bc,add(power(r1,7),power(r2,7))))

print("\nRATIONAL INTERVAL CERTIFICATION")
for name,val in [("a",a),("c",c),("r1",r1),("r2",r2),("C1(7)",C17)]:
    show(name,val)
assert r1[0]>0 and r1[1]<1
assert r2[0]>0 and r2[1]<1
assert C17[1]<0

Q4=35*lo**2+190*lo-1123
Q5=167*lo**2+382*lo-3871
Q6=19915*lo**2+14798*lo-329243
assert (Q4,Q5,Q6)==(F(230113,125),F(4163753,625),F(89403977,125))
print("\nPASS: exact reductions N_0,...,N_6 verified.")
print("PASS: N_4,N_5,N_6 are negative.")
print("PASS: C1(7)<0, hence N_k<0 for all k>=7.")
