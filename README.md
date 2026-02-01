# LocoMart: Smart Shopping & Delivery System

LocoMart is a comprehensive smart shopping platform designed to bridge the gap between local shops and customers. It features a robust web-based management system for admins and shop owners, complemented by mobile applications for customers and delivery personnel.

---

## 🚀 The Stack

### **Backend (Web & API)**
- **Language**: Python 3.x
- **Framework**: Flask
- **Libraries**: `mysql-connector-python`, `qrcode`, `pillow`, `demjson3`
- **Server**: Flask Development Server (Host: `0.0.0.0`, Port: `5100`)

### **Database**
- **Type**: MySQL
- **Schema**: `smart_shopping` (or `locomart_smart_shopping` as per configuration)
- **Engine**: MyISAM (optimized for fast reads)

### **Frontend (Web)**
- **Structure**: HTML5 Semantic Markup
- **Styling**: CSS3, Bootstrap (Modular components)
- **Engine**: Jinja2 Templates

### **Mobile Applications**
- **Platform**: Native Android
- **Language**: Java / Android SDK
- **Dependencies**: `Razorpay` (Payments), `Picasso`/`Glide` (Image Loading), `Google Material Design`
- **Minimum SDK**: 21 (Android 5.0)

---

## 🛠️ Setup Instructions

### 1. Database Setup
- Import the SQL schema provided in `database/newdb.sql` or `web-backend/smart_shopping.sql` into your MySQL server.
- Default connection settings are defined in `web-backend/database.py`:
  - **Host**: `localhost`
  - **User**: `root`
  - **Password**: (Empty by default)
  - **Port**: `3306`

### 2. Backend Initialization
- Navigate to the `web-backend` directory.
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- Run the application:
  ```bash
  python main.py
  ```

### 3. Mobile App Configuration
- Open the `android-app` folder in **Android Studio**.
- Ensure the API URL in the app's configuration (usually in a settings or constants file like `Ipsettings.java`) matches your backend's IP address.
- Build and run the project using Gradle.

---

## 🔌 API Connection

The system uses a Flask Blueprint named `api` for all mobile interactions. Key endpoints include:

- **Authentication**: `/api/login`, `/api/register`
- **Shopping**: `/api/viewshops`, `/api/viewcategory`, `/api/add_to_cart`, `/api/cart`
- **Orders**: `/api/myorders`, `/api/payments` (Integrated with Razorpay)
- **Delivery**: `/api/DeliveryOrders`, `/api/pickuped`, `/api/delivered`
- **Location**: `/api/updatepasslocation` (Real-time tracking for delivery boys)

---

## 📱 Mobile Applications

### **1. User Application**
A feature-rich app for customers to browse local inventory and manage orders.
- **Shop Discovery**: Browse shops based on proximity and rating.
- **Smart Catalog**: View products by category or rating suggestions.
- **Order Management**: Cart system, order history, and real-time delivery status.
- **Payments**: Secure checkout using Razorpay integration.
- **Interactive Features**: Send complaints, provide product ratings, and view QR codes for pick-up.

### **2. Delivery Boy Application**
A dedicated app for delivery personnel to manage logistics.
- **Order Alerts**: View nearby "Ordered" requests.
- **Delivery Lifecycle**: Manage status from "Picked Up" to "Delivered".
- **Navigation support**: Location services for real-time tracking during delivery.
- **Job History**: Track assigned and completed deliveries.

---

## 📂 Project Structure

- `/web-backend`: Flask application, route blueprints, and static assets.
- `/android-app`: Native Android source code and Gradle build configuration.
- `/database`: SQL scripts for database initialization.
- `/templates`: HTML templates for Admin and Shop Owner panels.

---
© 2024 LocoMart - Empowering Local Commerce.
