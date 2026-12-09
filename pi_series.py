# Two ways to approximate π with an infinite series
import math

# 1. Madhava–Leibniz: π = 4 (1 − 1/3 + 1/5 − 1/7 + …)
total = 0
for k in range(1000):
    total += (-1) ** k / (2 * k + 1)
madhava = 4 * total
print(f"Madhava, 1,000 terms:  {madhava:.10f}  error {abs(madhava - math.pi):.1e}")

# 2. Nilakantha: π = 3 + 4/(2·3·4) − 4/(4·5·6) + 4/(6·7·8) − …
value = 3.0
terms = 0
sign = 1
n = 2
while abs(value - math.pi) >= 1e-9:
    value += sign * 4 / (n * (n + 1) * (n + 2))
    sign = -sign
    n += 2
    terms += 1
print(f"Nilakantha, {terms} terms: {value:.10f}  error {abs(value - math.pi):.1e}")
