import re
import bcrypt
from database import add_user, get_user


def hash_password(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())


def check_password(password, password_hash):
    return bcrypt.checkpw(password.encode("utf-8"), password_hash)


def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None


def signup(username, email, password, confirm_password):
    username = username.strip()
    email = email.strip()

    if not username or not email or not password:
        return False, "Please fill in all fields."
    if len(username) < 3:
        return False, "Username must be at least 3 characters."
    if not is_valid_email(email):
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if password != confirm_password:
        return False, "Passwords do not match."

    password_hash = hash_password(password)
    if add_user(username, email, password_hash):
        return True, "Account created successfully. Please log in."
    return False, "Username or email already exists."


def login(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Please enter username and password."

    user = get_user(username)
    if user is None:
        return False, "Invalid username or password."

    stored_hash = user[2]
    if check_password(password, stored_hash):
        return True, "Login successful."
    return False, "Invalid username or password." 