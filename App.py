from flask import Flask, render_template, request, redirect, url_for
from models import db, Product, Category
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bunian.db'
app.config['SECRET_KEY'] = 'secret'
app.config['UPLOAD_FOLDER'] = 'static/images'

db.init_app(app)

with app.app_context():
    db.create_all()


# ======================
# Dashboard
# ======================
@app.route('/admin')
def admin_dashboard():
    total_products = Product.query.count()
    total_categories = Category.query.count()

    return render_template(
        'admin/admin_dashboard.html',
        total_products=total_products,
        total_categories=total_categories
    )


# ======================
# Categories
# ======================
@app.route('/admin/categories')
def admin_categories():
    categories = Category.query.all()
    return render_template('admin/admin_categories.html', categories=categories)


@app.route('/add_category', methods=['POST'])
def add_category():
    name = request.form['category_name']
    file = request.files.get('image')

    filename = None
    if file and file.filename != '':
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    new_category = Category(
        category_name=name,
        category_image=filename
    )

    db.session.add(new_category)
    db.session.commit()

    return redirect(url_for('admin_categories'))


@app.route('/delete_category/<int:category_id>', methods=['POST'])
def delete_category(category_id):
    category = Category.query.get_or_404(category_id)

    db.session.delete(category)
    db.session.commit()

    return redirect(url_for('admin_categories'))


# ======================
# Products
# ======================
@app.route('/admin/products')
def admin_products():
    products = Product.query.all()
    categories = Category.query.all()  # 👈 مهم جدا

    return render_template(
        'admin/admin_products.html',
        products=products,
        categories=categories
    )


@app.route('/add_product', methods=['POST'])
def add_product():
    file = request.files.get('image')
    filename = None

    if file and file.filename != '':
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    product = Product(
        name=request.form['name'],
        price=request.form['price'],
        description=request.form['description'],
        category_id=request.form['category_id'],

        # 👇 الجديد
        company=request.form.get('company'),
        size=request.form.get('size'),
        thickness=request.form.get('thickness'),
        suppliers=request.form.get('suppliers'),

        image=filename
    )

    db.session.add(product)
    db.session.commit()

    return redirect(url_for('admin_products'))

    db.session.add(product)
    db.session.commit()

    return redirect(url_for('admin_products'))


@app.route('/delete_product/<int:product_id>', methods=['POST'])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)

    db.session.delete(product)
    db.session.commit()

    return redirect(url_for('admin_products'))


if __name__ == '__main__':
    app.run(debug=True)

def seed_data():
    if Category.query.count() > 0:
        return

    materials = Category(category_name="Building Materials")
    db.session.add(materials)
    db.session.commit()

    product = Product(
        name="Steel (1 Ton)",
        price=39000,
        description="High quality steel",
        suppliers="Ezz, Suez, Al-Masryeen",
        company="Steel Companies",
        size="1 Ton",
        thickness="-",
        category_id=materials.category_id,
        image="steel.jpg"
    )

    db.session.add(product)
    db.session.commit()
with app.app_context():
    db.create_all()
    seed_data()