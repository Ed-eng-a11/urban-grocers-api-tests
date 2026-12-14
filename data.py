# Common request headers
headers = {
    "Content-Type": "application/json"
}

# Body used to create a new user (each test kit belongs to a fresh user)
user_body = {
    "firstName": "Andrea",
    "phone": "+11234567890",
    "address": "123 Elm Street, Hilltop"
}

# Base body for creating a kit; tests replace or remove the "name" field
kit_body = {
    "name": "a"
}
