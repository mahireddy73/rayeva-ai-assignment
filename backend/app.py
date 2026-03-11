import os
from flask import Flask, request, jsonify
from ai_service import generate_category_tags
from impact_logic import calculate_impact

app = Flask(__name__)

@app.route("/")
def home():
    return "Rayeva AI Assignment Running"

@app.route("/category", methods=["POST"])
def category():

    data = request.json

    product_name = data["product_name"]
    description = data["description"]

    result = generate_category_tags(product_name, description)

    return jsonify({"ai_result": result})

@app.route("/impact", methods=["POST"])
def impact():

    data = request.json

    quantity = data["quantity"]
    plastic_per_item = data["plastic_per_item"]

    result = calculate_impact(quantity, plastic_per_item)

    return jsonify(result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)