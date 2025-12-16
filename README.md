# 🛒 Cart Module API – Nexus Desktop POS (Week 4)

A complete **Cart Management Module** built for the Nexus Desktop POS system using **FastAPI**, **PostgreSQL**, and **JWT-based authentication**, supporting user-specific cart operations with stock validation and relational integrity.

---

## 🛠️ Tech Stack
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)
![Oracle](https://img.shields.io/badge/Oracle_Cloud-Free_VM-red?style=for-the-badge&logo=oracle)

---

## 📖 Overview
This repository contains **Week 4 – Cart Model & API Integration** for the Nexus Desktop POS Internship.  
The task focuses on building a secure, scalable cart system where authenticated users can add, view, update, and remove products while validating available stock and maintaining database relationships.

---

## 📁 Folder Structure
```
app/
├── routes/
│   └── cart.py
├── models/
│   ├── cart.py
│   ├── user.py
│   └── product.py
├── schemas/
│   └── cart.py
├── auth/
│   └── jwt_handler.py
├── database/
│   └── connection.py
├── main.py
└── README.md
```

---

## 🚀 API Endpoints

### ➕ POST `/cart/add`
Adds a product to the authenticated user's cart after validating stock.

### 📄 GET `/cart`
Returns all cart items for the logged-in user.

### ➖ POST `/cart/remove`
Removes an item or decreases quantity from cart.

---

## 🧠 Business Logic
- **is_in_stock(product_id, qty)** helper validates stock availability  
- JWT token used to extract user_id  
- User can only access their own cart  

---

## 🗄️ Database Design
- Fields: user_id, product_id, quantity, status  
- FK: Cart.user_id → User.id  
- FK: Cart.product_id → Product.id  
- Dummy data seeded for testing  

---

## 🧪 Testing & Verification
✔ Swagger UI tested  
✔ Postman requests validated  
✔ Stock limit checks verified  
✔ Token-based access confirmed  
✔ PgAdmin DB verification  
✔ Deployed on Oracle Free VM  

---

## 👤 Author
**Syed Shujaa Hussain**  
[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:web.shujaa10@gmail.com)  
[![GitHub](https://img.shields.io/badge/GitHub-000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Shujaa396)  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/syed-shujaa-hussain-69113b289)

---

🟢 **Task 4 (Week 4): Completed Successfully**
