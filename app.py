from flask import Flask, request
from models import Session, Base, engine, Category, Product

# Tables exist in the db file:
Base.metadata.create_all(engine)

app = Flask(__name__)

@app.route("/")
def main_route():
    return "<h1>Hello, Flask!</h1>"

# GET /categories: return all categories:
@app.route("/categories")
def get_categories():
    session = Session()
    categories = session.query(Category).all()

    result = []
    for row in categories:
        result.append(row.to_dict())

    return result

# GET /products: return all products:
@app.route("/products")
def get_products():
    session = Session()
    products = session.query(Product).all()

    result = []
    for row in products:
        result.append(row.to_dict())

    return result

# GET /products/<id>: return 1 product by id:
@app.route("/products/<int:product_id>")
def get_product_by_id(product_id):
    session = Session()
    product = session.query(Product).filter_by(id=product_id).first()

    if not product:
        return {"error": "product not found"}, 404

    return product.to_dict()

# GET /categories/<category_id>/products: return all prods in category (using relationship):
@app.route("/categories/<int:category_id>/products")
def get_products_by_category(category_id):
    session = Session()
    category = session.query(Category).filter_by(id=category_id).first()

    if not category:
        return {"error": "category not found"}, 404

    # Loop thru the prods for this category & turn them into dicts:
    result = []
    for item in category.products:
        result.append(item.to_dict())

    return result

# POST /products: create a new product:
@app.route("/products", methods=["POST"])
def create_product():
    session = Session()
    data = request.get_json()

    # Name is present & not empty:
    if "name" not in data or not data["name"]:
        return {"error": "name is required"}, 400

    # Price is present & positive:
    if "price" not in data:
        return {"error": "price is required"}, 400

    # Price is a no & greater than 0:
    try:
        price_value = float(data["price"])
    except Exception:
        return {"error": "price must be a positive number"}, 400

    if price_value <= 0:
        return {"error": "price must be a positive number"}, 400

    # Category exists:
    if "category_id" not in data:
        return {"error": "category_id is required"}, 400

    category = session.query(Category).filter_by(id=data["category_id"]).first()
    if not category:
        return {"error": "category not found"}, 400

    # Create product object:
    product = Product(
        name=data["name"],
        price=price_value,
        category_id=data["category_id"]
    )

    session.add(product)
    session.commit()

    return {
        "message": "product created",
        "product": product.to_dict()
    }

# PUT /products/<id>: update an existing product
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    session = Session()
    data = request.get_json()

    # Find product 1st:
    product = session.query(Product).filter_by(id=product_id).first()
    if not product:
        return {"error": "product not found"}, 404

    if "name" not in data or not data["name"]:
        return {"error": "name is required"}, 400

    if "price" not in data:
        return {"error": "price is required"}, 400

    try:
        price_value = float(data["price"])
    except Exception:
        return {"error": "price must be a positive number"}, 400

    if price_value <= 0:
        return {"error": "price must be a positive number"}, 400

    if "category_id" not in data:
        return {"error": "category_id is required"}, 400

    category = session.query(Category).filter_by(id=data["category_id"]).first()
    if not category:
        return {"error": "category not found"}, 400

    # Update fields 1:1:
    product.name = data["name"]
    product.price = price_value
    product.category_id = data["category_id"]
    session.commit()

    return {
        "message": "product updated",
        "product": product.to_dict()
    }

# DELETE /products/<id>: delete a product:
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    session = Session()

    product = session.query(Product).filter_by(id=product_id).first()
    if not product:
        return {"error": "product not found"}, 404
    session.delete(product)
    session.commit()

    return {"message": "product deleted"}


if __name__ == "__main__":
    app.run(debug=True)
    
