from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect

# Initialize SQLAlchemy instance
db = SQLAlchemy()

def init_db(app):
    """Initialize the database with the app"""
    db.init_app(app)
    