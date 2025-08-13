from flask import Flask, render_template, request, redirect, url_for, session
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)
app.secret_key = "your_secret_key"

# MongoDB connection
client = MongoClient("mongodb+srv://sowjanyasarav16:poorna16@cluster0.3zoipcj.mongodb.net/")
db = client["ecommerce"]
products_collection = db["products"]
orders_collection = db["orders"]

# Home page - product listing
@app.route('/')
def home():
    products = list(db.products.find())  # Fetch all products from MongoDB
    return render_template('home.html', products=products)


# Add to cart
@app.route('/add_to_cart/<product_id>')
def add_to_cart(product_id):
    product = products_collection.find_one({"_id": ObjectId(product_id)})
    if product:
        cart = session.get('cart', [])
        cart.append({
            'id': str(product['_id']),
            'title': product['title'],   # Changed from 'name' to 'title'
            'price': product['price']
        })
        session['cart'] = cart
    return redirect(url_for('cart'))

# Cart page
@app.route('/cart')
def cart():
    cart = session.get('cart', [])
    total = sum(item['price'] for item in cart)
    return render_template('cart.html', cart=cart, total=total)

# Checkout
@app.route('/checkout', methods=['POST'])
def checkout():
    name = request.form.get('name')
    email = request.form.get('email')
    cart = session.get('cart', [])
    total = sum(item['price'] for item in cart)

    order = {
        'name': name,
        'email': email,
        'items': cart,
        'total': total
    }
    orders_collection.insert_one(order)
    session['cart'] = []  # Clear cart
    return redirect(url_for('orders', email=email))

# Orders page
@app.route('/orders')
def orders():
    email = request.args.get('email')
    orders = list(orders_collection.find({'email': email}))
    return render_template('orders.html', orders=orders, email=email)

if __name__ == '__main__':
    app.run(debug=True)
