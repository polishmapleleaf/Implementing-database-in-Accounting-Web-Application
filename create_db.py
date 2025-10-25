from app import app
from extensions import db
from models import Product, Account, Transaction

with app.app_context():  # Flask needs this to know the app context
    db.create_all()
    print("Database created successfully ✅")
