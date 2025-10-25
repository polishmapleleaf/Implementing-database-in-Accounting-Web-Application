from flask import Flask, request, redirect, flash, render_template
from extensions import db
from models import Product, Account, Transaction

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///accounting.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "supersecretkey"

db.init_app(app)  # Use init_app instead of db = SQLAlchemy(app)


@app.route("/")
def index():
    from models import Product, Account, Transaction
    products = Product.query.all()
    account = Account.query.first()
    transactions = Transaction.query.order_by(Transaction.id.desc()).all()
    return render_template("index.html",
                           products=products,
                           account=account,
                           transactions=transactions)



@app.route("/buy", methods=["POST"])
def buy_product():
    from models import Product, Account, Transaction
    try:
        product_id = int(request.form.get("product_id"))
        quantity = int(request.form.get("quantity"))

        product = Product.query.get(product_id)
        account = Account.query.first()

        total_cost = product.price * quantity

        if account.balance >= total_cost:
            product.quantity += quantity
            account.balance -= total_cost

            transaction = Transaction(
                product_id=product.id,
                amount=quantity,
                total_price=total_cost,
                type="purchase"
            )

            db.session.add(transaction)
            db.session.commit()
            flash("Purchase successful!", "success")
        else:
            flash("Not enough balance!", "danger")

    except Exception as e:
        db.session.rollback()
        flash(f"Database error: {str(e)}", "danger")

    return redirect("/")



@app.route("/sell", methods=["POST"])
def sell_product():
    from models import Product, Account, Transaction
    try:
        product_id = int(request.form.get("product_id"))
        quantity = int(request.form.get("quantity"))

        product = Product.query.get(product_id)
        account = Account.query.first()

        if product.quantity >= quantity:
            total_price = product.price * quantity

            product.quantity -= quantity
            account.balance += total_price

            transaction = Transaction(
                product_id=product.id,
                amount=quantity,
                total_price=total_price,
                type="sale"
            )

            db.session.add(transaction)
            db.session.commit()
            flash("Sale successful!", "success")
        else:
            flash("Not enough stock to sell!", "danger")

    except Exception as e:
        db.session.rollback()
        flash(f"Database error: {str(e)}", "danger")

    return redirect("/")



if __name__ == "__main__":
    app.run(debug=True)
