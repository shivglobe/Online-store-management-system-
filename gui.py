import tkinter as tk
from tkinter import messagebox, ttk
from database import get_products, insert_product, update_product, delete_product
from auth import signup, login

class OnlineStoreApp:
    def __init__(self, root, conn):
        self.root = root
        self.conn = conn
        self.root.title("Online Store Management System")
        self.root.geometry("800x600")
        self.current_frame = None
        self.show_main_window()

    def clear_frame(self):
        if self.current_frame:
            self.current_frame.destroy()

    def show_main_window(self):
        self.clear_frame()
        self.current_frame = tk.Frame(self.root)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        # Navigation Bar
        nav_frame = tk.Frame(self.current_frame, bg="lightblue", height=50)
        nav_frame.pack(fill=tk.X)
        nav_frame.pack_propagate(False)

        tk.Label(nav_frame, text="Online Store", bg="lightblue", font=("Arial", 16)).pack(side=tk.LEFT, padx=10)
        tk.Button(nav_frame, text="Home", command=self.show_main_window).pack(side=tk.LEFT, padx=5)
        tk.Button(nav_frame, text="Products", command=self.show_products).pack(side=tk.LEFT, padx=5)
        tk.Button(nav_frame, text="Login", command=self.show_login).pack(side=tk.RIGHT, padx=5)
        tk.Button(nav_frame, text="Signup", command=self.show_signup).pack(side=tk.RIGHT, padx=5)

        # Main Content
        content_frame = tk.Frame(self.current_frame)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(content_frame, text="Welcome to Online Store Management System", font=("Arial", 18)).pack(pady=20)
        tk.Label(content_frame, text="Please login or signup to access the store.", font=("Arial", 12)).pack(pady=10)

        # Footer
        footer_frame = tk.Frame(self.current_frame, bg="lightgray", height=30)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        tk.Label(footer_frame, text="© 2023 Online Store Management System", bg="lightgray").pack()

    def show_add_product_window(self, username):
        add_window = tk.Toplevel(self.root)
        add_window.title("Add Product")
        add_window.geometry("400x300")

        tk.Label(add_window, text="Product Name:").pack(pady=5)
        name_entry = tk.Entry(add_window)
        name_entry.pack(pady=5)

        tk.Label(add_window, text="Price:").pack(pady=5)
        price_entry = tk.Entry(add_window)
        price_entry.pack(pady=5)

        tk.Label(add_window, text="Description:").pack(pady=5)
        desc_entry = tk.Entry(add_window)
        desc_entry.pack(pady=5)

        def add_product():
            name = name_entry.get()
            try:
                price = float(price_entry.get())
            except ValueError:
                messagebox.showerror("Error", "Invalid price")
                return
            description = desc_entry.get()
            if insert_product(self.conn, name, price, description):
                messagebox.showinfo("Success", "Product added successfully")
                add_window.destroy()
                self.show_store_window(username)
            else:
                messagebox.showerror("Error", "Failed to add product")

        tk.Button(add_window, text="Add", command=add_product).pack(pady=10)

    def show_edit_product_window(self, username, product):
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Product")
        edit_window.geometry("400x300")

        tk.Label(edit_window, text="Product Name:").pack(pady=5)
        name_entry = tk.Entry(edit_window)
        name_entry.insert(0, product[1])
        name_entry.pack(pady=5)

        tk.Label(edit_window, text="Price:").pack(pady=5)
        price_entry = tk.Entry(edit_window)
        price_entry.insert(0, str(product[2]))
        price_entry.pack(pady=5)

        tk.Label(edit_window, text="Description:").pack(pady=5)
        desc_entry = tk.Entry(edit_window)
        desc_entry.insert(0, product[3])
        desc_entry.pack(pady=5)

        def edit_product():
            name = name_entry.get()
            try:
                price = float(price_entry.get())
            except ValueError:
                messagebox.showerror("Error", "Invalid price")
                return
            description = desc_entry.get()
            if update_product(self.conn, product[0], name, price, description):
                messagebox.showinfo("Success", "Product updated successfully")
                edit_window.destroy()
                self.show_store_window(username)
            else:
                messagebox.showerror("Error", "Failed to update product")

        tk.Button(edit_window, text="Update", command=edit_product).pack(pady=10)

    def delete_product_confirm(self, username, product):
        if messagebox.askyesno("Confirm", f"Are you sure you want to delete '{product[1]}'?"):
            if delete_product(self.conn, product[0]):
                messagebox.showinfo("Success", "Product deleted successfully")
                self.show_store_window(username)
            else:
                messagebox.showerror("Error", "Failed to delete product")

    def show_products(self):
        self.clear_frame()
        self.current_frame = tk.Frame(self.root)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        # Navigation Bar
        nav_frame = tk.Frame(self.current_frame, bg="lightblue", height=50)
        nav_frame.pack(fill=tk.X)
        nav_frame.pack_propagate(False)

        tk.Label(nav_frame, text="Online Store", bg="lightblue", font=("Arial", 16)).pack(side=tk.LEFT, padx=10)
        tk.Button(nav_frame, text="Home", command=self.show_main_window).pack(side=tk.LEFT, padx=5)
        tk.Button(nav_frame, text="Products", command=self.show_products).pack(side=tk.LEFT, padx=5)
        tk.Button(nav_frame, text="Login", command=self.show_login).pack(side=tk.RIGHT, padx=5)
        tk.Button(nav_frame, text="Signup", command=self.show_signup).pack(side=tk.RIGHT, padx=5)

        # Products Content
        content_frame = tk.Frame(self.current_frame)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(content_frame, text="Available Products", font=("Arial", 18)).pack(pady=20)

        products = get_products(self.conn)
        if products:
            for product in products:
                product_frame = tk.Frame(content_frame, relief=tk.RAISED, borderwidth=1)
                product_frame.pack(fill=tk.X, pady=5)
                tk.Label(product_frame, text=f"{product[1]} - ${product[2]:.2f}", font=("Arial", 12)).pack(side=tk.LEFT, padx=10)
                tk.Label(product_frame, text=product[3], font=("Arial", 10)).pack(side=tk.LEFT, padx=10)
        else:
            tk.Label(content_frame, text="No products available.", font=("Arial", 12)).pack(pady=10)

        # Footer
        footer_frame = tk.Frame(self.current_frame, bg="lightgray", height=30)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        tk.Label(footer_frame, text="© 2023 Online Store Management System", bg="lightgray").pack()

    def show_login(self):
        login_window = tk.Toplevel(self.root)
        login_window.title("Login")
        login_window.geometry("300x200")

        tk.Label(login_window, text="Username:").pack(pady=5)
        username_entry = tk.Entry(login_window)
        username_entry.pack(pady=5)

        tk.Label(login_window, text="Password:").pack(pady=5)
        password_entry = tk.Entry(login_window, show="*")
        password_entry.pack(pady=5)

        def attempt_login():
            username = username_entry.get()
            password = password_entry.get()
            success, message = login(self.conn, username, password)
            if success:
                messagebox.showinfo("Success", message)
                login_window.destroy()
                self.show_store_window(username)
            else:
                messagebox.showerror("Error", message)

        tk.Button(login_window, text="Login", command=attempt_login).pack(pady=10)

    def show_signup(self):
        signup_window = tk.Toplevel(self.root)
        signup_window.title("Signup")
        signup_window.geometry("300x250")

        tk.Label(signup_window, text="Username:").pack(pady=5)
        username_entry = tk.Entry(signup_window)
        username_entry.pack(pady=5)

        tk.Label(signup_window, text="Password:").pack(pady=5)
        password_entry = tk.Entry(signup_window, show="*")
        password_entry.pack(pady=5)

        tk.Label(signup_window, text="Confirm Password:").pack(pady=5)
        confirm_entry = tk.Entry(signup_window, show="*")
        confirm_entry.pack(pady=5)

        def attempt_signup():
            username = username_entry.get()
            password = password_entry.get()
            confirm = confirm_entry.get()
            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match")
                return
            success, message = signup(self.conn, username, password)
            if success:
                messagebox.showinfo("Success", message)
                signup_window.destroy()
            else:
                messagebox.showerror("Error", message)

        tk.Button(signup_window, text="Signup", command=attempt_signup).pack(pady=10)

    def show_store_window(self, username):
        self.clear_frame()
        self.current_frame = tk.Frame(self.root)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        # Navigation Bar
        nav_frame = tk.Frame(self.current_frame, bg="lightblue", height=50)
        nav_frame.pack(fill=tk.X)
        nav_frame.pack_propagate(False)

        tk.Label(nav_frame, text="Online Store", bg="lightblue", font=("Arial", 16)).pack(side=tk.LEFT, padx=10)
        tk.Button(nav_frame, text="Home", command=lambda: self.show_store_window(username)).pack(side=tk.LEFT, padx=5)
        tk.Button(nav_frame, text="Products", command=lambda: self.show_store_window(username)).pack(side=tk.LEFT, padx=5)
        tk.Label(nav_frame, text=f"Welcome, {username}", bg="lightblue").pack(side=tk.RIGHT, padx=10)

        # Main Content
        content_frame = tk.Frame(self.current_frame)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(content_frame, text=f"Welcome to your Online Store, {username}!", font=("Arial", 18)).pack(pady=20)
        tk.Label(content_frame, text="You are now logged in. Manage our products.", font=("Arial", 12)).pack(pady=10)

        # Add Product Button
        tk.Button(content_frame, text="Add Product", command=lambda: self.show_add_product_window(username)).pack(pady=10)

        # Display Products
        products = get_products(self.conn)
        if products:
            for product in products:
                product_frame = tk.Frame(content_frame, relief=tk.RAISED, borderwidth=1)
                product_frame.pack(fill=tk.X, pady=5)
                tk.Label(product_frame, text=f"{product[1]} - ${product[2]:.2f}", font=("Arial", 12)).pack(side=tk.LEFT, padx=10)
                tk.Label(product_frame, text=product[3], font=("Arial", 10)).pack(side=tk.LEFT, padx=10)
                tk.Button(product_frame, text="Edit", command=lambda p=product: self.show_edit_product_window(username, p)).pack(side=tk.RIGHT, padx=5)
                tk.Button(product_frame, text="Delete", command=lambda p=product: self.delete_product_confirm(username, p)).pack(side=tk.RIGHT, padx=5)
        else:
            tk.Label(content_frame, text="No products available.", font=("Arial", 12)).pack(pady=10)

        # Footer
        footer_frame = tk.Frame(self.current_frame, bg="lightgray", height=30)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        tk.Label(footer_frame, text="© 2023 Online Store Management System", bg="lightgray").pack()
