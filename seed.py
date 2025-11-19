from models import Session, Base, engine, Category, Product

# Make sure tables are created before adding data:
Base.metadata.create_all(engine)

# Talk to db:
session = Session()

# Create 2 categories:
electronics = Category(name="Electronics")
clothing = Category(name="Clothing")

# Commit/save categories:
session.add(electronics)
session.add(clothing)
session.commit()

# Make 4 products (2 ea category):
laptop = Product(name="Laptop", price=999.99, category_id=1)
mouse = Product(name="Mouse", price=25.50, category_id=1)
shirt = Product(name="T-Shirt", price=19.99, category_id=2)
jeans = Product(name="Jeans", price=49.99, category_id=2)

# Add products 1 at a time:
session.add(laptop)
session.add(mouse)
session.add(shirt)
session.add(jeans)
session.commit()

print("Database seeded!")
session.close()
