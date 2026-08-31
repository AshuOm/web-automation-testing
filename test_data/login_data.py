VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

INVALID_LOGIN_DATA = [
    ("invalid_user", "invalid_password"),
    ("standard_user", "wrong_password"),
    ("wrong_user", "secret_sauce"),
]

LOCKED_USERNAME = "locked_out_user"
LOCKED_PASSWORD = "secret_sauce"

EMPTY_USERNAME = ""
EMPTY_PASSWORD = ""