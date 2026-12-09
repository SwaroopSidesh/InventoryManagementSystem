from database import get_connection
from mysql.connector import Error


# FUNCTION 1: ADD NEW PRODUCT

def add_product():

    print("\n========== ADD NEW PRODUCT ==========")

    product_name = input("Enter product name: ").strip()
    category = input("Enter product category: ").strip()

    if product_name == "":
        print("Product name cannot be empty!")
        return

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter initial quantity: "))

        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative!")
            return

    except ValueError:
        print("Please enter valid numeric values!")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        product_query = """
        INSERT INTO products (product_name, category, price, quantity)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            product_query,
            (product_name, category, price, quantity)
        )

        product_id = cursor.lastrowid

        # Record initial stock in the transaction history
        if quantity > 0:

            transaction_query = """
            INSERT INTO stock_transactions
            (product_id, transaction_type, quantity, remarks)
            VALUES (%s, 'IN', %s, %s)
            """

            cursor.execute(
                transaction_query,
                (product_id, quantity, "Initial stock")
            )

        connection.commit()
        print("\nProduct added successfully!")

    except Error as e:

        connection.rollback()
        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 2: VIEW ALL PRODUCTS

def view_products():

    print("\n========== AVAILABLE PRODUCTS ==========")

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT product_id, product_name, category, price, quantity
        FROM products
        ORDER BY product_id
        """

        cursor.execute(query)
        products = cursor.fetchall()

        if products:

            print("\nID | Product | Category | Price | Quantity")
            print("-" * 65)

            for product in products:

                print(
                    product[0], "|",
                    product[1], "|",
                    product[2], "|",
                    product[3], "|",
                    product[4]
                )

        else:

            print("No products found!")

    except Error as e:

        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 3: SEARCH PRODUCT

def search_product():

    print("\n========== SEARCH PRODUCT ==========")

    try:
        product_id = int(input("Enter product ID: "))

        if product_id <= 0:
            print("Product ID must be positive!")
            return

    except ValueError:
        print("Please enter a valid product ID!")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT product_id, product_name, category, price, quantity
        FROM products
        WHERE product_id = %s
        """

        cursor.execute(query, (product_id,))
        product = cursor.fetchone()

        if product:

            print("\nProduct Found!")
            print("Product ID :", product[0])
            print("Name       :", product[1])
            print("Category   :", product[2])
            print("Price      :", product[3])
            print("Quantity   :", product[4])

        else:

            print("Product not found!")

    except Error as e:

        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 4: UPDATE PRODUCT DETAILS

def update_product():

    print("\n========== UPDATE PRODUCT DETAILS ==========")

    try:
        product_id = int(input("Enter product ID to update: "))
    except ValueError:
        print("Please enter a valid product ID!")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        check_query = "SELECT product_id FROM products WHERE product_id = %s"
        cursor.execute(check_query, (product_id,))

        if cursor.fetchone() is None:
            print("Product not found!")
            return

        product_name = input("Enter new product name: ").strip()
        category = input("Enter new category: ").strip()

        try:
            price = float(input("Enter new price: "))

            if price < 0:
                print("Price cannot be negative!")
                return

        except ValueError:
            print("Please enter a valid price!")
            return

        update_query = """
        UPDATE products
        SET product_name = %s, category = %s, price = %s
        WHERE product_id = %s
        """

        cursor.execute(
            update_query,
            (product_name, category, price, product_id)
        )

        connection.commit()
        print("Product details updated successfully!")

    except Error as e:

        connection.rollback()
        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 5: STOCK IN

def stock_in():

    print("\n========== STOCK IN ==========")

    try:
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity received: "))

        if product_id <= 0 or quantity <= 0:
            print("Product ID and quantity must be positive!")
            return

    except ValueError:
        print("Please enter valid whole numbers!")
        return

    remarks = input("Enter remarks (optional): ").strip()

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        check_query = "SELECT product_id FROM products WHERE product_id = %s"
        cursor.execute(check_query, (product_id,))

        if cursor.fetchone() is None:
            print("Product not found!")
            return

        update_query = """
        UPDATE products
        SET quantity = quantity + %s
        WHERE product_id = %s
        """

        cursor.execute(update_query, (quantity, product_id))

        transaction_query = """
        INSERT INTO stock_transactions
        (product_id, transaction_type, quantity, remarks)
        VALUES (%s, 'IN', %s, %s)
        """

        cursor.execute(
            transaction_query,
            (product_id, quantity, remarks or "Stock received")
        )

        connection.commit()
        print("Stock added successfully!")

    except Error as e:

        connection.rollback()
        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 6: STOCK OUT

def stock_out():

    print("\n========== STOCK OUT ==========")

    try:
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity issued: "))

        if product_id <= 0 or quantity <= 0:
            print("Product ID and quantity must be positive!")
            return

    except ValueError:
        print("Please enter valid whole numbers!")
        return

    remarks = input("Enter remarks (optional): ").strip()

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        # Update only when enough stock is available
        update_query = """
        UPDATE products
        SET quantity = quantity - %s
        WHERE product_id = %s AND quantity >= %s
        """

        cursor.execute(update_query, (quantity, product_id, quantity))

        if cursor.rowcount == 0:

            check_query = "SELECT quantity FROM products WHERE product_id = %s"
            cursor.execute(check_query, (product_id,))
            product = cursor.fetchone()

            if product is None:
                print("Product not found!")
            else:
                print("Insufficient stock! Available quantity:", product[0])

            connection.rollback()
            return

        transaction_query = """
        INSERT INTO stock_transactions
        (product_id, transaction_type, quantity, remarks)
        VALUES (%s, 'OUT', %s, %s)
        """

        cursor.execute(
            transaction_query,
            (product_id, quantity, remarks or "Stock issued")
        )

        connection.commit()
        print("Stock issued successfully!")

    except Error as e:

        connection.rollback()
        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 7: INVENTORY REPORT

def inventory_report():

    print("\n========== INVENTORY REPORT ==========")

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT
            COUNT(*),
            COALESCE(SUM(quantity), 0),
            COALESCE(SUM(price * quantity), 0),
            COALESCE(SUM(CASE WHEN quantity <= 5 THEN 1 ELSE 0 END), 0)
        FROM products
        """

        cursor.execute(query)
        report = cursor.fetchone()

        print("Total Product Types :", report[0])
        print("Total Units in Stock:", report[1])
        print("Total Stock Value   :", report[2])
        print("Low Stock Products  :", report[3])

        print("\nProducts with 5 or fewer units:")

        low_stock_query = """
        SELECT product_id, product_name, quantity
        FROM products
        WHERE quantity <= 5
        ORDER BY quantity
        """

        cursor.execute(low_stock_query)
        low_stock_products = cursor.fetchall()

        if low_stock_products:

            for product in low_stock_products:
                print(
                    "ID:", product[0],
                    "| Name:", product[1],
                    "| Quantity:", product[2]
                )

        else:

            print("No low-stock products.")

    except Error as e:

        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()


# FUNCTION 8: TRANSACTION HISTORY

def transaction_history():

    print("\n========== STOCK TRANSACTION HISTORY ==========")

    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT
            st.transaction_id,
            p.product_name,
            st.transaction_type,
            st.quantity,
            st.transaction_date,
            st.remarks
        FROM stock_transactions st
        INNER JOIN products p
            ON st.product_id = p.product_id
        ORDER BY st.transaction_id DESC
        """

        cursor.execute(query)
        transactions = cursor.fetchall()

        if transactions:

            for transaction in transactions:

                print("\nTransaction ID :", transaction[0])
                print("Product        :", transaction[1])
                print("Type           :", transaction[2])
                print("Quantity       :", transaction[3])
                print("Date           :", transaction[4])
                print("Remarks        :", transaction[5])
                print("-" * 45)

        else:

            print("No transactions found!")

    except Error as e:

        print("Database Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()
