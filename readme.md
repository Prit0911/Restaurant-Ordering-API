# 🍽️ Restaurant Ordering API

A production-inspired RESTful backend for an online restaurant ordering system built with **Django** and **Django REST Framework**. The project follows a clean architecture with JWT authentication, role-based access control, CRUD operations, filtering, searching, ordering, and interactive API documentation using Swagger.

---

## 🚀 Features

### 👤 User Management
- Custom User Model
- JWT Authentication
- User Registration
- User Login
- User Profile Management
- Change Password
- Role-Based Users
  - Customer
  - Restaurant Owner
  - Delivery Partner
  - Admin

---

### 🏪 Restaurant Management

- Create Restaurant
- Update Restaurant
- Delete Restaurant
- Restaurant Listing
- Restaurant Details
- One Restaurant per Owner
- Restaurant Ownership Validation

---

### 🍔 Menu Management

#### Categories

- Create Category
- Update Category
- Delete Category
- List Categories

#### Menu Items

- Create Menu Item
- Update Menu Item
- Delete Menu Item
- Restaurant-wise Menu
- Stock Management

---

### 🔍 Filtering & Searching

Supports:

- Django Filter Backend
- SearchFilter
- OrderingFilter

Examples:

```
GET /api/menu/?search=pizza

GET /api/menu/?ordering=price

GET /api/menu/?category=1

GET /api/restaurants/?search=burger
```

---

### 🛒 Cart Module

- Add Item to Cart
- Update Quantity
- Remove Item
- Clear Cart
- Single Restaurant Validation
- Stock Validation
- Service Layer Architecture

---

### 📦 Order Module

- Create Order from Cart
- Order Items Snapshot
- Order Status Management

Current Status Flow:

```
PENDING
↓
CONFIRMED
↓
PREPARING
↓
READY
↓
OUT_FOR_DELIVERY
↓
DELIVERED
```

---

### 🔐 Authentication

JWT Authentication using:

- SimpleJWT

Protected APIs require:

```
Authorization: Bearer <access_token>
```

---

### 📄 API Documentation

Interactive API documentation is available using Swagger UI.

```
/api/docs/
```

OpenAPI Schema

```
/api/schema/
```

ReDoc

```
/api/redoc/
```

---

## 🛠 Tech Stack

- Python
- Django
- Django REST Framework
- SimpleJWT
- drf-spectacular
- django-filter
- SQLite (Development)

---

## 📂 Project Structure

```
restaurant_api/

├── cart/
├── common/
├── config/
├── menu/
├── orders/
├── restaurants/
├── users/

manage.py
requirements.txt
README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Prit0911/Restaurant-Ordering-API.git

cd Restaurant-Ordering-API
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Linux / macOS

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file.

Example:

```env
SECRET_KEY=your_secret_key
DEBUG=True
```

---

### Run Migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

---

### Create Superuser

```bash
python manage.py createsuperuser
```

---

### Run Server

```bash
python manage.py runserver
```

---

## API Endpoints

### Users

```
POST   /api/users/register/
POST   /api/users/login/
POST   /api/users/token/refresh/
GET    /api/users/profile/
POST   /api/users/change-password/
```

---

### Restaurants

```
GET
POST
PUT
PATCH
DELETE

/api/restaurants/
```

---

### Categories

```
/api/menu/categories/
```

---

### Menu Items

```
/api/menu/items/
```

---

### Cart

```
GET    /api/cart/
POST   /api/cart/add/
PATCH  /api/cart/items/{id}/
DELETE /api/cart/items/{id}/delete/
DELETE /api/cart/clear/
```

---

### Orders

```
GET
POST
PATCH

/api/orders/
```

---

## User Roles

| Role | Permissions |
|------|-------------|
| Customer | Browse menu, manage cart, place orders |
| Restaurant Owner | Manage restaurant, categories, menu, orders |
| Delivery Partner | View assigned deliveries |
| Admin | Full access |

---

## Design Principles

- Clean Project Structure
- Service Layer Architecture
- Role-Based Permissions
- Serializer Validation
- Transaction Management
- Business Logic Separation
- Reusable Components

---

## Future Enhancements

- ⭐ Reviews & Ratings
- ⭐ Wishlist / Favorites
- ⭐ Coupon System
- ⭐ Payment Gateway Integration
- ⭐ Delivery Partner Assignment
- ⭐ Order Tracking
- ⭐ Email Notifications
- ⭐ Push Notifications
- ⭐ Docker Support
- ⭐ PostgreSQL
- ⭐ Redis & Celery
- ⭐ CI/CD Pipeline
- ⭐ Unit & Integration Tests

---

## Author

**Prit Gajjar**

GitHub:
https://github.com/Prit0911

LinkedIn:
https://www.linkedin.com/in/prit-gajjar-7377a1173

---

## License

This project is licensed under the MIT License.