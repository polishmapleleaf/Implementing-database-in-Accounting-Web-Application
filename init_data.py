from app import app
from extensions import db
from models import Product, Account

with app.app_context():
    if not Account.query.first():
        account = Account(balance=1000.0)
        db.session.add(account)
        db.session.commit()
        print("Initial account created ✅")

    if not Product.query.first():
        p1 = Product(name="Apple", quantity=10, price=5)
        p2 = Product(name="Banana", quantity=20, price=2)
        db.session.add_all([p1, p2])
        db.session.commit()
        print("Initial products created ✅")
