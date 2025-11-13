from flask import Flask, jsonify, request, session
from flask_cors import CORS
from flask_session import Session

app = Flask(__name__)
CORS(app)

# Secret key for session management
app.secret_key = 'supersecretkey'
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# Sample product catalog
PRODUCTS = {
    1: {"id": 1, "name": "Laptop", "price": 999.99},
    2: {"id": 2, "name": "Smartphone", "price": 499.99},
    3: {"id": 3, "name": "Headphones", "price": 199.99},
    4: {"id": 4, "name": "Keyboard", "price": 49.99},
    5: {"id": 5, "name": "Mouse", "price": 29.99},
}

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(list(PRODUCTS.values()))

@app.route('/cart', methods=['GET'])
def get_cart():
    cart = session.get('cart', {})
    cart_items = []
    total = 0.0
    for product_id_str, quantity in cart.items():
        product_id = int(product_id_str)
        product = PRODUCTS.get(product_id)
        if product:
            item_total = product['price'] * quantity
            total += item_total
            cart_items.append({
                "product": product,
                "quantity": quantity,
                "total": item_total
            })
    return jsonify({"items": cart_items, "total": total})

@app.route('/cart/add', methods=['POST'])
def add_to_cart():
    data = request.json
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    if product_id not in PRODUCTS:
        return jsonify({"error": "Product not found"}), 404

    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + quantity
    session['cart'] = cart
    return jsonify({"message": "Added to cart", "cart": cart})

@app.route('/checkout', methods=['POST'])
def checkout():
    cart = session.get('cart', {})
    if not cart:
        return jsonify({"error": "Cart is empty"}), 400

    # Simulate order processing
    session.pop('cart', None)
    return jsonify({"message": "Checkout successful. Order placed."})

if __name__ == '__main__':
    app.run(debug=True)
