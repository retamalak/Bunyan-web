from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Category(db.Model):
    category_id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(100), nullable=False)
    category_image = db.Column(db.String(255))

    products = db.relationship('Product', backref='category', lazy=True)


class Product(db.Model):
    product_id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(150), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, nullable=False)

    #  الجديد
    company = db.Column(db.String(100))
    size = db.Column(db.String(50))
    thickness = db.Column(db.String(50))
    suppliers = db.Column(db.String(255))

    image = db.Column(db.String(255))

    category_id = db.Column(
        db.Integer,
        db.ForeignKey('category.category_id'),
        nullable=False
    )