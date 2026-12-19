import math

# LCM
a,b=4,6
gcd_val=math.gcd(a,b)
lcm_val = (a*b) // gcd_val
print(f"LCM of {a} and {b} is: {lcm_val}")

# prime check
def is_prime(n):
    if n <= 1: return False
    if n == 2: return True
    if n % 2 == 0: return False

    limit = int(math.sqrt(n))
    for i in range(3, limit+1, 2):
        if n%i == 0:
            return False
    return True

print("Is 29 prime? ", is_prime(29))

# Sieve of Eratosthenes
def sieve_of_eratosthenes(limit):
    primes = [True] * (limit + 1)
    primes[0] = primes[1] = False

    for p in range(2, int(limit**0.5)+1):
        if primes[p]:
            for i in range(p*p, limit+1, p):
                primes[i] = False
    
    return [p for p in range(limit + 1) if primes[p]]

print(sieve_of_eratosthenes(100))

#  Negative Wrapping
grid_width = 10
x = 0

x = (x-1) % grid_width
print(x)

# Bucketing
users = [101,102,103,104,105]
servers = ["Server A","Server B","Server C"]

for u_id in users:
    index = u_id % len(servers)
    print(f"User {u_id} is assigned to {servers[index]}") 

# GCD Recursive
def gcd_recursive(a, b):
    if b == 0:
        return a
    return gcd_recursive(b, a % b)

print(f"GCD of 234 and 486 is: {gcd_recursive(234, 486)}")  

# Optimization 

def sum_upto_n(n):
    return (n*(n+1)) // 2  # O(1)
print("Sum of first 100 numbers: ", sum_upto_n(100))

def fib_bad(n):    # O(1.618^n) -> O(2^n)
    if n<=1: return n
    return fib_bad(n-1) + fib_bad(n-2) 

def fib_extremely_fast(n): # O(n)
    a,b = 0,1
    for _ in range(n):
        a,b = b, a+b
    return a

seed=42

def simple_random():
    global seed
    seed = (seed* 110035152445 + 12345) % (2**31)
    return seed

print("Random number: ", simple_random())
print("Random number: ", simple_random())
print("Random number: ", simple_random())

# Bitwise Optimization

# 8=1000, 7 = 0111 in binary . then 1000 AND 0111 = 0000
def is_power_of_two(n):
    if n <= 0: return False
    return ( n&(n-1) ) == 0 # O(1)

# Bit skimming
FLY = 1 # 0001
INVISIBLE = 2 # 0010
FAST = 4 # 0100

player_status = FLY | FAST # 0101 (5)
if player_status & FAST:
    print("Player is fast")


""" Exercise """

# 1
def assign_house (roll_number):
    houses = ["Red", "Blue", "Green", "Yellow"]
    return houses[roll_number % len(houses)]


print(f"Roll number 105 is assigneed to house: {assign_house(105)}")

# 2
def get_next_prime(n):
    if n <= 1: return 2
    n = (n + 1) | 1
    while True:
        if is_prime(n):
            return n
        n = n+1
        n = (n + 1) | 1
        

print(f"Next prime after 10 is: {get_next_prime(10)}")
print(f"Next prime after 14 is: {get_next_prime(14)}")