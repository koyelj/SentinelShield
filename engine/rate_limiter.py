
import time
from collections import defaultdict, deque


MAX_REQUESTS = 20
TIME_WINDOW = 60

request_history = defaultdict(deque)


def check_rate_limit(ip_address):

    current_time = time.time()

    requests = request_history[ip_address]

    while requests and current_time - requests[0] > TIME_WINDOW:
        requests.popleft()

    if len(requests) >= MAX_REQUESTS:
        return False

    requests.append(current_time)

    return True


def get_request_count(ip_address):

    current_time = time.time()
    requests = request_history[ip_address]

    while requests and current_time - requests[0] > TIME_WINDOW:
        requests.popleft()

    return len(requests)


if __name__ == "__main__":

    test_ip = "127.0.0.1"

    for i in range(22):

        allowed = check_rate_limit(test_ip)

        if allowed:
            print(f"Request {i + 1}: ALLOWED")
        else:
            print(f"Request {i + 1}: RATE LIMIT EXCEEDED")
