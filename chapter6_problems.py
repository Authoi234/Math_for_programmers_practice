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

# Bit ID in DB for x users = log_2 (x)
# Doubling time = 72/growth_rate