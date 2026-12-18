import time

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