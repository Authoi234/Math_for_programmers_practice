import time, hashlib

def predict_traffic_linear(minutes):
    return 100 * minutes

def predict_traffic_exponential(minutes):
    return 2 ** minutes

# print("Traffic prediction after 10 minutes (linear):", predict_traffic_linear(10))
# print("Traffic prediction after 10 minutes (exponential):", predict_traffic_exponential(10))
# print("Traffic prediction after 30 minutes (linear):", predict_traffic_linear(30))
# print("Traffic prediction after 30 minutes (exponential):", predict_traffic_exponential(30))

def retry_with_backoff(max_retries):
    waitTime = 1
    for i in range(max_retries):
        try:
            # server_call()
            print(f"Attempt {i+1}: successful!")
            return
        except:
            print(f"Failed! Waiting {waitTime} seconds before retrying...")
            time.sleep(waitTime)
            waitTime *= 2  # Exponential backoff

# retry_with_backoff(5)


"""
Bit ID in DB for x users = log_2 (x)

Doubling time = 72/growth_rate

base different but growth is same
log_a N = (log_b N)/(log_b a)
but, 1/(log_b a) is constant
In, Big O notation, constant is ignored
therefore, log_a N = log_b N
No need to write base in Big O notation
O(log N) = O(log_2 N) = O(log_10 N) = O(ln N) = O(log_x N)
"""

def power(base, exp):
    res = 1
    while exp > 0:
        if exp % 2 == 1:
            res *= base
        base = base * base
        exp = exp // 2
    return res

# print("3^50 =", power(3, 50)) # 717897987691852588770249

def binarySearchLog(lines, target):
    low = 0
    high = len(lines) - 1
    steps = 0

    while low <= high:
        steps += 1 
        mid = (low + high) // 2

        if lines[mid] == target:
            return f"Found at line {mid} in {steps} steps!"

        elif lines[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return "Not found"

# def find_related_products_extremely_slow(users): # O(N^2)
#     recommendations = []

#     for user in users:
#         for other_user in users:
#             if user.history == other_user.history:
#                 recommendations.append(other_user.lastBuy)

def find_related_products_fast(users): # O(N)
    historyMap = {}
    recommendations = []

    for user in users:
        if user.history not in historyMap:
            historyMap[user.history] = []
        historyMap[user.history].append(user.lastBuy)

    for user in users:
        commonBuys = historyMap.get(user.history, [])
        recommendations.extend(commonBuys)

    return recommendations

# def calculate_discount_dangerous(n):
#     if n<=1:
#         return n

#     return calculate_discount_dangerous(n-1) + calculate_discount_dangerous(n-2)

"""
Fibonacci growth rate or Total calls = phi ^ n = (1.61803...)^n
"""

memo = {}

def calculate_discount_fast(n): # O(N)
    if n in memo:
        return memo[n]

    if n <= 1:
        return n
    
    result = calculate_discount_fast(n-1) + calculate_discount_fast(n-2)

    memo[n] = result
    return result

# Example middleware for rate limiting

# Rate limiter
class RateLimiter:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill = time.time()

    def allow_request(self):
        now = time.time()
        elapsed = now - self.last_refill
        new_tokens = elapsed * self.refill_rate
        self.tokens = min(self.capacity, self.tokens + new_tokens)
        self.last_refill = now

        if self.tokens >= 1:
            self.tokens -= 1
            return True

        else:
            return False

# Consistent Hashing

def get_server(user_id,servers):
    hash_val = int(hashlib.md5(user_id.encode()).hexdigest(), 16)
    position = hash_val % 360

    for server_pos in sorted(servers.keys()):
        if position <= server_pos:
            return servers[server_pos]
        return servers[list(servers.keys())[0]]

# Bloom Filter
"""
how much ram for bit array needed to reduce the false positive most is
P = (1-e^(-kn/m))^k
That is approximatation, where,
m = size of bit array (how much memory)
n= the number of stored usernames
k= number of hash functions
"""

class BloomFilter:
    def __init__(self, size):
        self.size = size
        self.bit_array = [0]*size

    def _hash(self, string, seed):
        total = 0
        for char in string:
            total = (total * seed) + ord(char)
        return total % self.size

    def add(self, string):
        pos1 = self._hash(string, 11)
        pos2 = self._hash(string, 17)
        pos3 = self._hash(string, 23)

        self.bit_array[pos1] = 1
        self.bit_array[pos2] = 1
        self.bit_array[pos3] = 1

    def check(self, string):
        pos1 = self._hash(string, 11)
        pos2 = self._hash(string, 17)
        pos3 = self._hash(string, 23)

        if self.bit_array[pos1] and self.bit_array[pos2] and self.bit_array[pos3]:
            return "Might exists  99% guarantee"
        else:
            return "Does not exists"

# bf = BloomFilter(10)
# bf.add("cool_rocky")
# print(bf.check("new_user"))
# print(bf.check("cool_rocky"))

# Amdahl's law
"""
Amdahl's Law
speedup = 1/((1-p) + p/n)
where,
p = how much part of code can be parallel
n = number of servers
so, 1-p is the serial part of code in fraction or percentage

if serial part is 20%
then, 
for 1 server , speed is 1 times
for 100 servers , speed is 4.8 times
for lim(servers -> infinity) , speed will approach 5 times
"""

def amdahl_limit(p, n_servers):
    speedup = 1 / (1-p + p/n_servers)
    return speedup

# p = 0.80
# print(f"1 server: {amdahl_limit(p,1)}x") # 1x
# print(f"100 server: {amdahl_limit(p,100)}x") # 4.80769...x
# print(f"10000 server: {amdahl_limit(p,10000)}x") # 4.99800079x