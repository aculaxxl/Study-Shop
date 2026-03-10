# Study-Shop

**Study-Shop** is a specialized e-commerce backend. I built this project to implement complex retail logic, focusing on reliable inventory management, automated order processing, and asynchronous notifications.

### **Key Features**

*   **Smart Inventory**: Automatic stock reduction when an order is placed and instant restoration if an order is deleted.
*   **Asynchronous Tasks**: Background email notifications for admins using **Celery** and **Redis**.
*   **Secure Authentication**: Support for **JWT tokens** and **Google OAuth 2.0** social login.
*   **Automated Profiles**: User profiles are created automatically via **Django signals** immediately after registration.
*   **Product Ecosystem**: Categories, stock tracking, and a review system (one review per user per product).

### **Tech Stack**

**Backend**
*   **Python 3.11 / Django 5.x**
*   **Django REST Framework (DRF)**
*   **SimpleJWT** (Authentication)
*   **drf-yasg** (Swagger/API documentation)
*   **PostgreSQL** (Main database)
*   **Celery & Redis** (Background tasks)

**Infrastructure**
*   **Docker & Docker Compose** (Containerization)

### **Installation & Setup**

**Prerequisites**
*   Docker & Docker Compose

**Running with Docker**
1. **Clone the repository**:
   ```bash
   git clone https://github.com/aculaxxl/Study-Shop
   cd Study-Shop
2. Start the application:
    ```bash
    docker-compose up --build
3. Initialize the database (run in a new terminal):
    ```bash
    docker-compose exec web python manage.py migrate
4.  Access the Services
    API Documentation (Swagger): http://localhost:8000/swagger/ — Interactive portal to test all API endpoints.
    Admin Panel: http://localhost:8000/admin/ — Manage products, categories, and orders.

Note: The main API root is located at http://localhost:8000/api/. Use the Swagger UI to interact with specific resources like /products/, /cart/, or /orders/.

Project author: Yelyzaveta Novitska
