
from collections import defaultdict
from datetime import datetime, timezone

ip_activity = defaultdict(lambda: {
    "total_requests": 0,
    "blocked_requests": 0,
    "last_seen": None,
    "status": "NORMAL"
})


def record_ip_activity(ip_address, blocked=False):
    current_time = datetime.now(timezone.utc).isoformat()

    activity = ip_activity[ip_address]

    activity["total_requests"] += 1
    activity["last_seen"] = current_time

    if blocked:
        activity["blocked_requests"] += 1
        activity["status"] = "SUSPICIOUS"


def get_ip_activity():
    return [
        {
            "ip_address": ip,
            **details
        }
        for ip, details in ip_activity.items()
    ]


if __name__ == "__main__":
    record_ip_activity("127.0.0.1")
    record_ip_activity("127.0.0.1", blocked=True)

    for item in get_ip_activity():
        print(item)
