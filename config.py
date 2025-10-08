class Config:
    SECRET_KEY = 'your-secret-key-here'
    JWT_SECRET_KEY = 'jwt-secret-key'
    
    # Database
    SQLALCHEMY_DATABASE_URI = 'sqlite:///sso.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # avoids unnecessary overhead
    
    # URLs
    AUTH_SERVER_URL = 'http://localhost:5000'
    CLIENT_APP1_URL = 'http://localhost:5001'
    CLIENT_APP2_URL = 'http://localhost:5002'
    CLIENT_APP3_URL = 'http://localhost:5003'
