from flask import Flask, request, render_template, redirect, make_response
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import jwt  # ✅ Direct PyJWT use karo
from datetime import datetime, timedelta
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shared.config import Config

app = Flask(__name__)
app.config.from_object(Config)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sso.db'

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True)
    password_hash = db.Column(db.String(128))
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@app.route('/login', methods=['GET', 'POST'])
def login():
    redirect_url = request.args.get('redirect', '/dashboard')
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            # ✅ Manual JWT token banao
            payload = {
                'username': username,
                'exp': datetime.utcnow() + timedelta(hours=24),
                'iat': datetime.utcnow()
            }
            token = jwt.encode(payload, 'jwt-secret-key', algorithm='HS256')
            
            response = make_response(redirect(redirect_url))
            response.set_cookie(
                'sso_token',
                token,
                httponly=True,
                samesite="Lax",
                domain="localhost",
                max_age=24*60*60
            )
            return response
        
        return render_template('login.html', error='Wrong password!')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return "<h1>Login Success! SSO working hai!</h1>"

@app.route('/')
def home():
    return redirect('/login')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username='admin').first():
            user = User(username='admin', password_hash=generate_password_hash('password123'))
            db.session.add(user)
            db.session.commit()
            print("✅ Default user created: admin/password123")
    
    print("🚀 Auth server starting on http://localhost:5000")
    app.run(debug=True, port=5000, host='localhost')