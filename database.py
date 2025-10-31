import sqlite3

def create_connection(db_file):
    """Create a database connection to the SQLite database specified by db_file"""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_tables(conn):
    """Create tables: users and products"""
    try:
        cursor = conn.cursor()
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        ''')
        # Create products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                description TEXT
            )
        ''')
        conn.commit()
    except sqlite3.Error as e:
        print(e)

def insert_sample_products(conn):
    """Insert sample products into the database"""
    products = [
        ('Laptop', 999.99, 'High-performance laptop for work and gaming'),
        ('Mouse', 29.99, 'Wireless ergonomic mouse'),
        ('Keyboard', 49.99, 'Mechanical keyboard with RGB lighting'),
        ('Monitor', 199.99, '27-inch 4K monitor'),
        ('Headphones', 79.99, 'Noise-cancelling wireless headphones')
    ]
    try:
        cursor = conn.cursor()
        cursor.executemany('INSERT OR IGNORE INTO products (name, price, description) VALUES (?, ?, ?)', products)
        conn.commit()
    except sqlite3.Error as e:
        print(e)

def get_products(conn):
    """Fetch all products from the database"""
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products')
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(e)
        return []

def insert_product(conn, name, price, description):
    """Insert a new product into the database"""
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO products (name, price, description) VALUES (?, ?, ?)', (name, price, description))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(e)
        return False

def update_product(conn, product_id, name, price, description):
    """Update an existing product in the database"""
    try:
        cursor = conn.cursor()
        cursor.execute('UPDATE products SET name = ?, price = ?, description = ? WHERE id = ?', (name, price, description, product_id))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(e)
        return False

def delete_product(conn, product_id):
    """Delete a product from the database"""
    try:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(e)
        return False

def add_user(conn, username, password_hash):
    """Add a new user to the database"""
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password_hash))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False  # Username already exists
    except sqlite3.Error as e:
        print(e)
        return False

def get_user(conn, username):
    """Get user by username"""
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        return cursor.fetchone()
    except sqlite3.Error as e:
        print(e)
        return None
