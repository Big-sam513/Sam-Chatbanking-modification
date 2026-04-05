
from . import database_helper

# Global variables for current session (will be set when user logs in)
current_account_id = None
current_balance = None
current_pin = None
attempt = 0

def login_user(account_number):
    """Login user and set session variables"""
    global current_account_id, current_balance, current_pin

    account = database_helper.get_account_by_number(account_number)
    if account:
        current_account_id = account[0]  # account_id
        current_balance = account[11]    # balance
        current_pin = account[10]        # pin
        return True
    return False

def get_current_balance():
    """Get current user's balance from database"""
    global current_account_id
    if current_account_id:
        return database_helper.get_balance(current_account_id)
    return None

def update_current_balance(new_balance):
    """Update current user's balance in database"""
    global current_account_id, current_balance
    if current_account_id:
        success = database_helper.update_balance(current_account_id, new_balance)
        if success:
            current_balance = new_balance
        return success
    return False

def verify_current_pin(entered_pin):
    """Verify PIN for current user"""
    global current_account_id
    if current_account_id:
        return database_helper.verify_pin(current_account_id, entered_pin)
    return False

def get_current_beneficiaries():
    """Get beneficiaries for current user"""
    global current_account_id
    if current_account_id:
        return database_helper.get_beneficiaries(current_account_id)
    return []

def add_current_beneficiary(name, account, bank):
    """Add beneficiary for current user"""
    global current_account_id
    if current_account_id:
        return database_helper.add_beneficiary(current_account_id, name, account, bank)
    return False

def save_current_transaction(recipient_account, recipient_name, recipient_bank, amount, fee, description=""):
    """Save transaction for current user"""
    global current_account_id
    if current_account_id:
        return database_helper.save_transaction(
            current_account_id, recipient_account, recipient_name,
            recipient_bank, amount, fee, description
        )
    return False

def save_current_data_purchase(plan_type, amount, phone_number):
    """Save data purchase for current user"""
    global current_account_id
    if current_account_id:
        return database_helper.save_data_purchase(current_account_id, plan_type, amount, phone_number)
    return False

def get_current_transaction_history(limit=10):
    """Get transaction history for current user"""
    global current_account_id
    if current_account_id:
        return database_helper.get_transaction_history(current_account_id, limit)
    return []
