import tkinter as tk
from database import create_connection, create_tables, insert_sample_products
from gui import OnlineStoreApp

def main():
    # Create database connection
    conn = create_connection("online_store.db")
    if conn is not None:
        # Create tables
        create_tables(conn)
        # Insert sample products
        insert_sample_products(conn)
    else:
        print("Error! Cannot create the database connection.")
        return

    # Create Tkinter root window
    root = tk.Tk()
    # Initialize the app
    app = OnlineStoreApp(root, conn)
    # Run the application
    root.mainloop()
    # Close the database connection when the app closes
    conn.close()

if __name__ == "__main__":
    main()
