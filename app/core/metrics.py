from prometheus_client import Counter, Gauge, Histogram

# Total requests
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP Requests",
    ["method", "endpoint"]
)

# Request latency
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "Request latency",
    ["endpoint"]
)

# Active users
ACTIVE_USERS = Gauge(
    "active_users",
    "Number of active users"
)

# Login count
LOGIN_COUNT = Counter(
    "user_logins_total",
    "Total user logins"
)

# Error count
ERROR_COUNT = Counter(
    "http_errors_total",
    "Total HTTP errors",
    ["endpoint", "status"]
)