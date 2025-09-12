from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
CORS(app, supports_credentials=True)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)

# Import models so migrations detect them
from models import User, Product  # Add Order if it exists

# Register blueprints
from backend.routes.auth_routes import auth_bp
from routes.admin import admin_bp
from backend.routes.order_routes import orders_bp

app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(orders_bp, url_prefix="/orders")

if __name__ == "__main__":
	app.run(debug=True)