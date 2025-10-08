import jwt
from functools import wraps
from flask import request, redirect

def verify_token(token):
    try:
        SECRET_KEY = 'jwt-secret-key'
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        username = payload['username']  # Manual payload se username
        return {'username': username}
    except Exception as e:
        print(f"Token error: {e}")
        return None

def require_auth(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.cookies.get('sso_token')
        
        if not token:
            print("No token found")
            return redirect("http://localhost:5000/login?redirect=" + request.url)
        
        user_data = verify_token(token)
        if not user_data:
            print("Invalid token")
            return redirect("http://localhost:5000/login?redirect=" + request.url)
        
        print(f"User authenticated: {user_data}")
        request.user = user_data
        return f(*args, **kwargs)
    
    return decorated_function

def get_current_user():
    token = request.cookies.get('sso_token')
    if token:
        return verify_token(token)
    return None
