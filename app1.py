from flask import Flask, render_template, request, redirect
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shared.auth_utils import require_auth, get_current_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'

@app.route('/')
@require_auth  # Yeh decorator lagaya - auth check karega
def home():
    user = get_current_user()
    return f"<h1>Welcome to App 1!</h1><p>Hello {user}!</p>"

if __name__ == '__main__':
    print("🚀 Client App 1 starting on http://localhost:5001")
    app.run(debug=True, port=5001, host='localhost')  # host='localhost' add karo