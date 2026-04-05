

import pymysql as pm


def get_connection():
    return pm.connect(host="localhost", user="root", password="oluwaferanmi", database="sam_bank")


def create_account(account_number, bvn, phone, fname, mname, lname, dob, address, email, pin, balance=10000):
    """Create a new account in the database"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = """
        INSERT INTO accounts
        (account_number, bvn, phone_number, first_name, middle_name, last_name,
         date_of_birth, address, email, pin, balance)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (account_number, bvn, phone, fname, mname, lname, dob, address, email, pin, balance))
        db.commit()

        # Get the account ID that was just created
        account_id = cursor.lastrowid

        cursor.close()
        db.close()

        print("Account created successfully!")
        return account_id

    except Exception as e:
        print(f"Error creating account: {e}")
        return None

def get_account_by_number(account_number):
    
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = "SELECT * FROM accounts WHERE account_number = %s"
        cursor.execute(sql, (account_number,))

        account = cursor.fetchone()
        cursor.close()
        db.close()

        return account

    except Exception as e:
        print(f" Error getting account: {e}")
        return None

def get_account_by_id(account_id):
    """Get account information by account ID"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = "SELECT * FROM accounts WHERE account_id = %s"
        cursor.execute(sql, (account_id,))

        account = cursor.fetchone()
        cursor.close()
        db.close()

        return account

    except Exception as e:
        print(f"Error getting account: {e}")
        return None

def update_balance(account_id, new_balance):
    """Update account balance"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = "UPDATE accounts SET balance = %s WHERE account_id = %s"
        cursor.execute(sql, (new_balance, account_id))
        db.commit()

        cursor.close()
        db.close()

        return True

    except Exception as e:
        print(f" Error updating balance: {e}")
        return False

def verify_pin(account_id, entered_pin):
    """Verify if the entered PIN matches the account PIN"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = "SELECT pin FROM accounts WHERE account_id = %s"
        cursor.execute(sql, (account_id,))

        result = cursor.fetchone()
        cursor.close()
        db.close()

        if result and result[0] == entered_pin:
            return True
        return False

    except Exception as e:
        print(f" Error verifying PIN: {e}")
        return False


def save_transaction(sender_id, recipient_account, recipient_name, recipient_bank, amount, fee, description=""):
    """Save a transaction to the database"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = """
        INSERT INTO transactions
        (sender_account_id, recipient_account_number, recipient_name, recipient_bank, amount, service_fee, description)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (sender_id, recipient_account, recipient_name, recipient_bank, amount, fee, description))
        db.commit()

        cursor.close()
        db.close()

        return True

    except Exception as e:
        print(f" Error saving transaction: {e}")
        return False

def get_transaction_history(account_id, limit=10):
    """Get recent transactions for an account"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = """
        SELECT * FROM transactions
        WHERE sender_account_id = %s
        ORDER BY transaction_date DESC
        LIMIT %s
        """

        cursor.execute(sql, (account_id, limit))
        transactions = cursor.fetchall()

        cursor.close()
        db.close()

        return transactions

    except Exception as e:
        print(f" Error getting transactions: {e}")
        return []


def add_beneficiary(account_id, beneficiary_name, beneficiary_account, beneficiary_bank):
    """Add a beneficiary to an account"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = """
        INSERT INTO beneficiaries
        (account_id, beneficiary_name, beneficiary_account, beneficiary_bank)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (account_id, beneficiary_name, beneficiary_account, beneficiary_bank))
        db.commit()

        cursor.close()
        db.close()

        return True

    except Exception as e:
        print(f" Error adding beneficiary: {e}")
        return False

def get_beneficiaries(account_id):
    """Get all beneficiaries for an account"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = "SELECT * FROM beneficiaries ORDER BY created_at DESC"
        cursor.execute(sql,)
# WHERE account_id = %s
        beneficiaries = cursor.fetchall()
        cursor.close()
        db.close()

        return beneficiaries
    except Exception as e:
        print(f" Error getting beneficiaries: {e}")
        return []


def save_data_purchase(account_id, plan_type, amount, phone_number):
    """Save a data or airtime purchase"""
    try:
        db = get_connection()
        cursor = db.cursor()

        sql = """
        INSERT INTO data_purchases
        (account_id, plan_type, amount, phone_number)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (account_id, plan_type, amount, phone_number))
        db.commit()

        cursor.close()
        db.close()

        return True

    except Exception as e:
        print(f" Error saving data purchase: {e}")
        return False

def get_balance(account_id):
    """Get current balance for an account"""
    account = get_account_by_id(account_id)
    if account:
        return account[11] 
    return None

def account_exists(account_number):
    """Check if an account number exists"""
    account = get_account_by_number(account_number)
    return account is not None

def get_account_id_by_number(account_number):
    """Get account ID by account number"""
    account = get_account_by_number(account_number)
    if account:
        return account[0] 
    return None