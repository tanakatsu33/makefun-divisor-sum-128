import os
import sys
from functools import cache
from glob import glob
from math import gcd, isqrt

primes = []
for p in range(2, 1000):
    if all(p % q for q in primes if q * q <= p):
        primes.append(p)

def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def rho(n):
    c = 1
    while True:
        y = 2
        r = g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                z = y
                q = 1
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                z = (z * z + c) % n
                g = gcd(x - z, n)
        if g != n:
            return g
        c += 1

def factor(n, out):
    if n == 1:
        return
    s = isqrt(n)
    if s * s == n:
        parts = []
        factor(s, parts)
        out.extend(parts * 2)
    elif prime(n):
        out.append(n)
    else:
        d = rho(n)
        factor(d, out)
        factor(n // d, out)

@cache
def sigma(n):
    out = []
    for p in primes:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
    factor(n, out)
    counts = {}
    for p in out:
        counts[p] = counts.get(p, 0) + 1
    result = 1
    for p, e in counts.items():
        result *= (p ** (e + 1) - 1) // (p - 1)
    return result

files = glob(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/*.in')
source = open(files[0]) if files else sys.stdin
values = list(map(int, source.read().split()))
answer = '\n'.join(str(sigma(n)) for n in values[1:values[0] + 1]) + '\n'
if files:
    folder = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, os.path.basename(files[0])[:-3] + '.out'), 'w') as target:
        target.write(answer)
else:
    sys.stdout.write(answer)
