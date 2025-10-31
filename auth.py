import hashlib
from database import add_user, get_user

def hash_password(password):
    """Hash a password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def signup(conn, username, password):
    """Sign up a new user"""
    if not username or not password:
        return False, "Username and password cannot be empty"
    password_hash = hash_password(password)
    if add_user(conn, username, password_hash):
        return True, "Signup successful"
    else:
        return False, "Username already exists"

def login(conn, username, password):
    """Login a user"""
    if not username or not password:
        return False, "Username and password cannot be empty"
    user = get_user(conn, username)
    if user and user[2] == hash_password(password):
        return True, "Login successful"
    else:
        return False, "Invalid username or password"
