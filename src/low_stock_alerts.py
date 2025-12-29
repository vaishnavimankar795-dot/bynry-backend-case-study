@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def get_low_stock_alerts(company_id):
    alerts = []

    warehouses = Warehouse.query.filter_by(company_id=company_id).all()

    for warehouse in warehouses:
        inventories = Inventory.query.filter_by(warehouse_id=warehouse.id).all()

        for inventory in inventories:
            product = Product.query.get(inventory.product_id)

            # Helper functions assumed to exist:
            # - has_recent_sales(product_id)
            # - get_low_stock_threshold(product_type)
            # - get_primary_supplier(product_id)
            # - get_average_daily_sales(product_id)
            #
            # In a production system, these would likely live in
            # dedicated services or data access layers.

            # Only consider products with recent sales
            if not has_recent_sales(product.id):
                continue

            threshold = get_low_stock_threshold(product.product_type)

            if inventory.quantity < threshold:
                supplier = get_primary_supplier(product.id)
                avg_daily_sales = get_average_daily_sales(product.id)

                days_until_stockout = None
                if avg_daily_sales and avg_daily_sales > 0:
                    days_until_stockout = inventory.quantity // avg_daily_sales

                alerts.append({
                    "product_id": product.id,
                    "product_name": product.name,
                    "sku": product.sku,
                    "warehouse_id": warehouse.id,
                    "warehouse_name": warehouse.name,
                    "current_stock": inventory.quantity,
                    "threshold": threshold,
                    "days_until_stockout": days_until_stockout,
                    "supplier": {
                        "id": supplier.id,
                        "name": supplier.name,
                        "contact_email": supplier.contact_email
                    }
                })

    return {
        "alerts": alerts,
        "total_alerts": len(alerts)
    }, 200
