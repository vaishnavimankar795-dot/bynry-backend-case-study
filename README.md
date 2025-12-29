# Bynry Backend Case Study – StockFlow

## 📌 Overview
This repository contains my solution for the **Backend Engineering Intern case study at Bynry Inc**.  
The case study focuses on **backend code review, database design, and API development** for a B2B inventory management system used by utility companies.

The solution emphasizes **clean backend logic, data integrity, scalability, and real-world assumptions**.

---

## 📄 Case Study Write-up (MANDATORY)
Detailed explanations, assumptions, schema design, and reasoning are documented here:

👉 **Google Doc Link:**  
https://docs.google.com/document/d/18jsYySLDGiegypJMG2TuH7G9N5MW1_9fQdQx-Yk43gw/edit?usp=sharing  

**Access:** Anyone with the link (Viewer)

---

## 🧩 Part 1: Code Review & Debugging
Reviewed an existing product creation API and identified issues related to:
- Missing input validation
- SKU uniqueness handling
- Transaction safety
- Error handling and rollback
- Data consistency

A corrected and improved implementation was provided with:
- Required field validation
- SKU uniqueness checks
- Safe database session handling
- Optional inventory creation logic

📁 File: `src/create_product.py`

---

## 🗄️ Part 2: Database Design
Designed a scalable and normalized database schema to support:
- Multiple companies and warehouses
- Product inventory tracking
- Supplier relationships
- Product bundles

Also identified missing requirements and documented clear assumptions to handle real-world edge cases.

📌 **Detailed explanation available in the Google Doc.**

---

## 🚨 Part 3: Low-Stock Alerts API
Implemented an API endpoint to generate **low-stock alerts per company**, considering:
- Multiple warehouses
- Product-wise thresholds
- Recent sales activity
- Supplier details
- Estimated days until stock-out

Handled edge cases such as:
- Products without recent sales
- Zero or missing average daily sales

📁 File: `src/low_stock_alerts.py`

---

## 🧠 Assumptions
- Low-stock thresholds are configurable per product type.
- Recent sales are defined as sales within the last 30 days.
- Each product has at least one primary supplier.
- Average daily sales data is available for stock-out estimation.

---

## 🛠️ Tech Stack
- Python
- Flask
- SQLAlchemy
- PostgreSQL (assumed)

---

## 📝 Notes
This implementation focuses on **backend correctness, readability, and real-world design decisions**, rather than production deployment or UI integration.
