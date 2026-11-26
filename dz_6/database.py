import sqlite3

DB_FILE = "shop.db"

def create_tables():
  conn = sqlite3.connect(DB_FILE)
  cur = conn.cursor()

  cur.execute(
      "PRAGMA foreign_keys = ON;"
  )

  #клиенты
  cur.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        );
    """)

  #заказы
  cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            plan TEXT NOT NULL,
            quan INTEGER NOT NULL CHECK (quan > 0),
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        );
    """)

  conn.commit()
  conn.close()

def save_customer(name, email):
  conn = sqlite3.connect(DB_FILE)
  cur = conn.cursor()

  cur.execute(
      "INSERT INTO customers (name, email) VALUES (?, ?);", (name, email)
  )
  new_id = cur.lastrowid

  conn.commit()

  cur.execute("SELECT * FROM customers WHERE id = ?;", (new_id,))
  print("новый клиент:", cur.fetchone())

  conn.close()
  return new_id


def save_order(customer_id, plan, quan):
  conn = sqlite3.connect(DB_FILE)
  cur = conn.cursor()
  cur.execute("PRAGMA foreign_keys = ON;")
  cur.execute(
      "INSERT INTO orders (customer_id, plan, quan) VALUES (?, ?, ?);",
      (customer_id, plan, quan),
  )

  conn.commit()
  conn.close()
