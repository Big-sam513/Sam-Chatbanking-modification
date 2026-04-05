
import pymysql as pm


def get_connection():
    return pm.connect(host="localhost", user="root", password="oluwaferanmi")

# print(get_connection())
# print("connection successful")

def create_database():
    """Create the sam_bank database"""
    try:
        db = pm.connect(host="localhost", user="root", password="oluwaferanmi")
        cursor = db.cursor()

        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS sam_bank")
        print("Database 'sam_bank' created successfully!")

        cursor.close()
        db.close()
        return True

    except Exception as e:
        print(f" Error creating database: {e}")
        return False

def create_tables():
    """Create all the tables in the sam_bank database"""
    try:
        # Connect to the sam_bank database
        db = pm.connect(host="localhost", user="root", password="oluwaferanmi", database="sam_bank")
        cursor = db.cursor()

        # Table 1: accounts - Store customer information
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                account_id INT AUTO_INCREMENT PRIMARY KEY,
                account_number CHAR(10) UNIQUE NOT NULL,
                bvn VARCHAR(11) NOT NULL UNIQUE,
                phone_number VARCHAR(11) NOT NULL UNIQUE,
                first_name VARCHAR(20) NOT NULL,
                middle_name VARCHAR(20),
                last_name VARCHAR(20) NOT NULL,
                date_of_birth CHAR(20),
                address VARCHAR(200),
                email VARCHAR(100) NOT NULL UNIQUE,
                pin VARCHAR(4) NOT NULL UNIQUE,
                balance DECIMAL(15, 2) DEFAULT 10000,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print(" Table 'accounts' created!")

        # Table 2: transactions - Store all money transfers
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INT AUTO_INCREMENT PRIMARY KEY,
                sender_account_id INT NOT NULL,
                recipient_account_number CHAR(20),
                recipient_name VARCHAR(100) NOT NULL,
                recipient_bank VARCHAR(50) NOT NULL,
                amount DECIMAL(15, 2) NOT NULL,
                service_fee DECIMAL(10, 2),
                description TEXT,
                status VARCHAR(20) DEFAULT 'completed',
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (sender_account_id) REFERENCES accounts(account_id) ON DELETE RESTRICT
            )
        """)
        print(" Table 'transactions' created!")

        # Table 3: beneficiaries - Store saved recipients
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS beneficiaries (
                beneficiary_id INT AUTO_INCREMENT PRIMARY KEY,
                account_id INT NOT NULL,
                beneficiary_name VARCHAR(100) NOT NULL,
                beneficiary_account VARCHAR(20),
                beneficiary_bank VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_id) REFERENCES accounts(account_id) ON DELETE RESTRICT
            )
        """)
        print(" Table 'beneficiaries' created!")

        # Table 4: data_purchases - Store airtime and data purchases
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS data_purchases (
                purchase_id INT AUTO_INCREMENT PRIMARY KEY,
                account_id INT NOT NULL,
                plan_type VARCHAR(50),
                amount DECIMAL(10, 2),
                phone_number VARCHAR(11),
                purchase_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_id) REFERENCES accounts(account_id) ON DELETE RESTRICT
            )
        """)
        print(" Table 'data_purchases' created!")

        cursor.execute("Alter TABLE accounts DROP INDEX pin;")
    

        db.commit()
        cursor.close()
        db.close()
        return True

    except Exception as e:
        print(f" Error creating tables: {e}")
        return False
    
def main():
    """Run the complete database setup"""
    print("=" * 50)
    print(" SAM BANK - DATABASE SETUP")
    print("=" * 50)

    print("\n Step 1: Creating database...")
    if not create_database():
        print(" Database setup failed!")
        return

    print("\nStep 2: Creating tables...")
    if not create_tables():
        print(" Table creation failed!")
        return

if __name__ == "__main__":
    main()