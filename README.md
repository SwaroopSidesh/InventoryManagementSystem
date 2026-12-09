# Inventory Management System

A beginner-friendly Python and MySQL command-line project.

## Features

1. Add products
2. View all products
3. Search products by ID
4. Update product details
5. Record stock coming in
6. Record stock going out
7. Generate an inventory report
8. View stock transaction history

## Technologies

- Python
- MySQL
- MySQL Connector/Python
- python-dotenv

## Project files

- `database_schema.sql` – creates the database and tables.
- `database.py` – connects Python to MySQL.
- `inventory.py` – contains the inventory functions.
- `main.py` – starts the application menu.
- `.env` – stores local database credentials (create this yourself).

## Setup

1. Open this folder in VS Code.
2. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Open `database_schema.sql` in MySQL Workbench and execute it.
4. Create a MySQL application user in Workbench. Example:

   ```sql
   CREATE USER IF NOT EXISTS 'inventory_user'@'localhost'
   IDENTIFIED BY 'ChooseYourOwnPassword';

   GRANT ALL PRIVILEGES ON inventory_db.*
   TO 'inventory_user'@'localhost';

   FLUSH PRIVILEGES;
   ```

   If the user already exists, set its password to the password you choose:

   ```sql
   ALTER USER 'inventory_user'@'localhost'
   IDENTIFIED BY 'ChooseYourOwnPassword';
   ```

5. In the project folder, make a copy of `.env.example` and name the copy `.env`.
6. Open `.env` and replace `CHANGE_THIS_TO_YOUR_MYSQL_PASSWORD` with the same password used when creating the MySQL user. Do not share or upload `.env`.
7. Test the connection:

   ```powershell
   python testConnection.py
   ```

8. Start the application:

   ```powershell
   python main.py
   ```

## Notes

- Product quantities cannot become negative through the Stock Out feature.
- Stock In and Stock Out actions are recorded in `stock_transactions`.
- The initial quantity entered when adding a product is also recorded as an IN transaction.
- The low-stock report uses a threshold of 5 units.
