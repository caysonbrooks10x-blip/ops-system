from flask import Flask
from app.routes import register_routes
from app.database import init_db
import os

def create_app():
    app = Flask(__name__,
        template_folder='../templates',
        static_folder='../static')
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-ops-2024')
    app.config['DATA_DIR'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    
    init_db(app)
    register_routes(app)
    
    return app
