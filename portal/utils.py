import hashlib, hmac, base64
import os
from django.http import HttpResponse

#Generating a random salt 
def generate_salt(length=16):
    return os.urandom(length).hex()

#Hashing the password with the salt
def hash_password(salt, password):
    hash_obj = hashlib.sha256()
    hash_obj.update((salt+password).encode('utf-8'))
    return hash_obj.hexdigest()

def create_salted_password(password):
    salt = generate_salt()
    hashed_password = hash_password(salt, password)
    return salt, hashed_password

#verfing password during login
def verify_password(salt, password, hashed_password):
    try:
        return hash_password(salt, password) == hashed_password
    except ValueError:
        return False
    
#Helper function to calculate new marks    
def calculate_new_marks(existing, new):
    return existing + new

# Function to generate a session token for the teacher
def generate_session_token(user_id, secret_key):
    print(user_id, secret_key)
    data = f"{user_id}"
    signature = hmac.new(secret_key.encode(), data.encode(), hashlib.sha256).hexdigest()
    token = f"{user_id}:{signature}"
    return base64.urlsafe_b64encode(token.encode()).decode()

# Function to verify the session token
def verify_token(token, secret_key):
    try:
        decoded = base64.urlsafe_b64decode(token.encode()).decode()
        teacher_id, signature = decoded.split(':')
        expected_sig = hmac.new(secret_key.encode(), teacher_id.encode(), hashlib.sha256).hexdigest()
        if hmac.compare_digest(signature, expected_sig):
            return int(teacher_id)
    except Exception:
        pass
    return None