# Bynry Backend Case Study – StockFlow

## Overview
This repository contains my solutions for the Backend Engineering Intern case study at Bynry Inc. The case study focuses on code review, database design, and API implementation for a B2B inventory management system.

---

## Part 1: Code Review & Debugging
- Identified issues related to input validation, SKU uniqueness, database consistency, and scalability.
- Provided a corrected implementation with safer database operations and error handling.

File: `src/create_product.py`

---

## Part 2: Database Design
- Designed a scalable schema to support multi-warehouse inventory, suppliers, and product bundles.
- Identified missing requirements and documented assumptions.

(Details explained in the submitted Google Document.)

---

## Part 3: Low-Stock Alerts API
- Implemented an API endpoint to fetch low-stock alerts per company.
- Handled multiple warehouses, supplier details, and edge cases.

File: `src/low_stock_alerts.py`

---

## Assumptions
- Products have configurable low-stock thresholds.
- Recent sales are defined within the last 30 days.
- Each product has at least one supplier.
- Average daily sales are available for stockout calculation.

---

## Tech Stack
- Python
- Flask
- SQLAlchemy
- PostgreSQL (assumed)

---

## Notes
This implementation focuses on clarity, correctness, and real-world backend design considerations rather than production deployment.
