from decimal import Decimal
from flask import request

@app.route('/api/products', methods=['POST'])
def create_product():
    try:
        data = request.json

        # Validate required fields
        required_fields = ['name', 'sku', 'price']
        for field in required_fields:
            if field not in data:
                return {"error": f"{field} is required"}, 400

        # Check SKU uniqueness
        if Product.query.filter_by(sku=data['sku']).first():
            return {"error": "SKU already exists"}, 400

        # Create product
        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=Decimal(data['price'])
        )

        db.session.add(product)
        db.session.flush()  # Get product ID safely

        # Helper functions / external logic assumed to exist
        # In a real system, inventory, sales, and supplier data
        # may be handled by separate services or modules

        # Create inventory if warehouse info is provided
        if 'warehouse_id' in data and 'initial_quantity' in data:
            inventory = Inventory(
                product_id=product.id,
                warehouse_id=data['warehouse_id'],
                quantity=data['initial_quantity']
            )
            db.session.add(inventory)

        db.session.commit()

        return {"message": "Product created successfully", "product_id": product.id}, 201

    except Exception:
        db.session.rollback()
        return {"error": "Internal server error"}, 500
