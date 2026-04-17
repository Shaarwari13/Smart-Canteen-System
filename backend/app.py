from flask import Flask, request, jsonify

app = Flask(__name__)

orders = []

@app.route("/place-order", methods=["POST"])
def place_order():
    data = request.json
    orders.append(data)

    return jsonify({
        "message": "Order received successfully",
        "order": data
    })

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)

if __name__ == "__main__":
    app.run(debug=True)