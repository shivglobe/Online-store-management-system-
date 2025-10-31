# TODO List for Online Store Management System

## 1. Project Setup
- [x] Create project directory: online_store
- [x] Set up basic file structure

## 2. Database Module (database.py)
- [x] Create SQLite database connection
- [x] Create users table (id, username, password_hash)
- [x] Create products table (id, name, price, description)
- [x] Insert sample products into database
- [ ] Add insert_product function
- [ ] Add update_product function
- [ ] Add delete_product function

## 3. Authentication Module (auth.py)
- [x] Implement password hashing using hashlib
- [x] Create signup function: check if username exists, hash password, insert user
- [x] Create login function: verify username and hashed password

## 4. GUI Module (gui.py)
- [x] Create main Tkinter window
- [x] Implement navigation bar (buttons for Home, Products, etc.)
- [x] Create login dialog window
- [x] Create signup dialog window
- [x] Create main store window with:
  - [x] Navigation
  - [x] Items list (display products from database)
  - [x] Footer (copyright label)
- [x] Handle window switching after login
- [ ] Add "Add Product" button in store window
- [ ] Add "Edit" and "Delete" buttons for each product
- [ ] Create popup windows for add/edit product forms

## 5. Main Entry Point (main.py)
- [x] Import necessary modules
- [x] Initialize database
- [x] Run the Tkinter application

## 6. Testing
- [x] Test user signup
- [x] Test user login
- [x] Verify GUI elements (nav, footer, items display)
- [x] Run the application: python main.py
- [ ] Test CRUD operations for products
