import os

# Base URL of the Urban Grocers test server, without a trailing slash.
# Each TripleTen server instance has its own URL, so it is read from the
# URL_SERVICE environment variable instead of being hard-coded.
URL_SERVICE = os.getenv(
    "URL_SERVICE", "https://your-server.containerhub.tripleten-services.com"
).rstrip("/")

CREATE_USER_PATH = "/api/v1/users/"
KITS_PATH = "/api/v1/kits"
