from flask import Flask, render_template, request, redirect
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shared.auth_utils import require_auth, get_current_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'

@app.route('/')
@require_auth
def home():
    user = get_current_user()
    return f"""
    <h1>Welcome to App 2 - Document Management!</h1>
    <p>Hello {user['username']}!</p>
    <p><a href="http://localhost:5000">Auth Server</a> | 
       <a href="http://localhost:5001">App 1</a> | 
       <a href="http://localhost:5003">App 3</a></p>
    """

if __name__ == '__main__':
    print("🚀 Client App 2 starting on http://localhost:5002")
    app.run(debug=True, port=5002, host='localhost')