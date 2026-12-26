"""Exact independent checks for the diagonal two-value theorem."""
from fractions import Fraction as Q
from math import comb, ceil


def log_interval(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    partial = sum(2*z**j/j for j in range(1,65,2))
    return partial, partial + 2*z**65/(65*(1-z*z))


def bounds(u):
    b = (1+u-2*u*u)/(2*u)
    p,q = log_interval(u*(1+u))
    a,c = log_interval(Q(2))
    j,k = log_interval((1+u)/(16*(1-u)))
    return b,p-b*(4*c+k),q-b*(4*a+j)


def good(n,d):
    return d > 0 and all(
        comb(d+n+j-2,d-1)-comb(d+j-1,d-1) >= comb(n-d,j)
        for j in range(1,n-d+1,2))


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    lo = Q(88315748136308254,10**17)
    hi = lo + Q(1,10**17)
    upper,_,negative = bounds(lo)
    lower,positive,_ = bounds(hi)
    assert negative < 0 < positive
    assert Q(1829929624154043,10**16) < lower < upper < Q(1829929624154045,10**16)
    print("PASS. Certified rational bounds on u and delta.")
    assert 2*10**26*9 < 65*8*3**65
    high = []
    for n in range(2,100):
        d = ceil(lower*n)
        assert d == ceil(upper*n)
        assert not good(n,d-1) and good(n,d+1)
        if good(n,d):
            high.append(n)
    print("PASS. Both comparisons checked for each n from 2 to 99.")
    assert high == [6,11,12,17,22,23,28,33,34,39,44,50,55,61,66,72,77,82,83,88,93,94,99]
    print("Upper Hilbert depth attained at:",*high)
    a,b,c,d = (Q(i,1000) for i in (172,204,350,410))
    assert (1-a)*(1+b+d)**3 < 11**2*a*c*(1-b-d)*(1+c)
    assert (1-b)*(1+a+c)**3 > 7**2*b*d*(1-a-c)*(1+d)
    assert b*(1-a-c)/((1-b)*(a+1+c)) < Q(81,1000)
    assert (1-b-c)*(1+c) > (c+Q(1,100))*(b+1+c)
    e = d-Q(1,100)
    assert (1-a-e)*(1+e) < e*(a+1+e)
    assert 1/c + 1/(1-b-d)+1/(1+a+c) < 8
    assert 1/(1-b)+1/c+1/(1-b-d)+1/(1+a+c)+1/a+1/(1+c) < 24
    assert 11*Q(81,1000)*Q(50,49) < Q(19,20)
    print("PASS. Uniform estimates on the Stirling rectangle.")


if __name__ == "__main__":
    main()
