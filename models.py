from sqlalchemy import create_engine, ForeignKey, Float
from sqlalchemy.orm import declarative_base, mapped_column, Mapped, sessionmaker, relationship

# Connect to the db file (store.db):
engine = create_engine("sqlite:///store.db", echo=True)
Base = declarative_base()
# Start db:
Session = sessionmaker(bind=engine)

class Category(Base):
    __tablename__ = "categories"

    # Cols:
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()

    # 1 category: many products:
    products: Mapped[list["Product"]] = relationship("Product", back_populates="category")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name
        }

# Product table: each product belongs to 1 category:
class Product(Base):
    __tablename__ = "products"

    # Cols:
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    price: Mapped[float] = mapped_column()
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))

    # Link back to category: (1 category):
    category: Mapped["Category"] = relationship("Category", back_populates="products")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "category_id": self.category_id
        }
