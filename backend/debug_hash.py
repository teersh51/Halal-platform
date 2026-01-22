from app.core.security import get_password_hash

try:
    print("Attempting to hash 'password123'")
    hash = get_password_hash("password123")
    print(f"Success: {hash}")
except Exception as e:
    print(f"Error: {e}")
