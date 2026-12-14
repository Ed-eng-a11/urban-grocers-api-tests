import data
import sender_stand_request

# Boundary values for the "name" field (allowed length: 1 to 511 characters)
NAME_511_CHARS = "Abcd" * 127 + "abC"   # longest allowed value
NAME_512_CHARS = "Abcd" * 127 + "abcD"  # one character over the limit


# Return a copy of the kit body with "name" set to the given value
def get_kit_body(name):
    current_kit_body = data.kit_body.copy()
    current_kit_body["name"] = name
    return current_kit_body


# Create a new user and return its authentication token
def get_new_user_token():
    user_response = sender_stand_request.post_new_user(data.user_body.copy())
    return user_response.json()["authToken"]


# Positive checks: status 201 and the same "name" echoed in the response
def positive_assert(kit_body):
    kit_response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
    assert kit_response.status_code == 201
    assert kit_response.json()["name"] == kit_body["name"]


# Negative check: the request must be rejected with status 400
def negative_assert_code_400(kit_body):
    kit_response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
    assert kit_response.status_code == 400


# Test 1. Minimum allowed length (1 character)
def test_create_kit_1_letter_in_name_get_success_response():
    positive_assert(get_kit_body("a"))


# Test 2. Maximum allowed length (511 characters)
def test_create_kit_511_letters_in_name_get_success_response():
    assert len(NAME_511_CHARS) == 511
    positive_assert(get_kit_body(NAME_511_CHARS))


# Test 3. Below the allowed length (0 characters)
def test_create_kit_empty_name_get_error_response():
    negative_assert_code_400(get_kit_body(""))


# Test 4. Above the allowed length (512 characters)
def test_create_kit_512_letters_in_name_get_error_response():
    assert len(NAME_512_CHARS) == 512
    negative_assert_code_400(get_kit_body(NAME_512_CHARS))


# Test 5. Special characters are allowed
def test_create_kit_special_symbols_in_name_get_success_response():
    positive_assert(get_kit_body("\"№%@\","))


# Test 6. Spaces are allowed
def test_create_kit_spaces_in_name_get_success_response():
    positive_assert(get_kit_body(" A Aaa "))


# Test 7. Digits are allowed
def test_create_kit_numbers_in_name_get_success_response():
    positive_assert(get_kit_body("123"))


# Test 8. The "name" parameter is missing from the request
def test_create_kit_no_name_get_error_response():
    kit_body = data.kit_body.copy()
    kit_body.pop("name")
    negative_assert_code_400(kit_body)


# Test 9. Wrong parameter type (number instead of string)
def test_create_kit_number_type_name_get_error_response():
    negative_assert_code_400(get_kit_body(123))
