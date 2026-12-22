import math

def fib(x):
    a, b = 0, 1
    for _ in range(x):
        a, b = b, a + b
    return a

N = int(input())

for i in range(N):
    m, n = map(int, input().split())
    
    # 利用性質：gcd(F_m, F_n) = F_gcd(m, n)
    g = math.gcd(m, n)
    print(fib(g))