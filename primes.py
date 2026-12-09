# Is it prime? Then count the primes below 100.


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


n = int(input("Number: "))

if is_prime(n):
    print(f"{n} is prime")
else:
    print(f"{n} is not prime")

count = 0
for k in range(100):
    if is_prime(k):
        count += 1
print(f"Primes below 100: {count}")
