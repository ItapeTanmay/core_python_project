from database.db import *
from models.fee_transactions import fee_transactions
from mysql.connector import Error


def add_fee_transaction():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            fees_id = int(input("Enter fees id: "))
            amount = float(input("Enter payment amount: "))
        except ValueError as e:
            raise ValueError("Fees ID must be a number and amount must be a valid decimal number.")
        
        payment_date = input("Enter payment date (yyyy-mm-dd): ").strip()
        payment_mode = input("Enter payment mode (cash/card/upi/netbanking/cheque): ").strip().lower()

        allowed_modes = {"cash", "card", "upi", "netbanking", "cheque"}
        if fees_id <= 0:
            raise ValueError("Fees id must be a positive integer.")
        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero.")
        if not payment_date or not payment_mode:
            raise ValueError("Payment date and mode are required.")
        if payment_mode not in allowed_modes:
            raise ValueError(f"Payment mode must be one of: {', '.join(sorted(allowed_modes))}")

        transaction = fee_transactions(fees_id, amount, payment_date, payment_mode)
        query = "INSERT INTO fees_transaction(fees_id, amount, payment_date, payment_mode) values(%s,%s,%s,%s)"
        values = (transaction.fees_id, transaction.amount, transaction.payment_date, transaction.payment_mode)
        cursor.execute(query, values)
        conn.commit()
        print("Fee transaction recorded.")
    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def view_fee_transactions():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM fees_transaction")
        rows = cursor.fetchall()
        if not rows:
            print("No fee transactions found.")
        else:
            for row in rows:
                print(f"transaction id: {row[0]}\nfees id: {row[1]}\namount: {row[2]}\npayment date: {row[3]}\npayment mode: {row[4]}")
                print("--------------------")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def search_fee_transaction():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            transaction_id = int(input("Enter transaction id: "))
        except ValueError:
            raise ValueError("Transaction ID must be a number.")
        
        if transaction_id <= 0:
            raise ValueError("Transaction id must be a positive integer.")
        
        query = "SELECT * FROM fees_transaction WHERE transaction_id = %s"
        values = (transaction_id,)
        cursor.execute(query, values)
        row = cursor.fetchone()
        if row:
            print(f"transaction id: {row[0]}\nfees id: {row[1]}\namount: {row[2]}\npayment date: {row[3]}\npayment mode: {row[4]}")
        else:
            print("Fee transaction not found.")
    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def update_fee_transaction():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            transaction_id = int(input("Enter transaction id to update: "))
            amount = float(input("Enter new payment amount: "))
        except ValueError as e:
            raise ValueError("Transaction ID must be a number and amount must be a valid decimal number.")
        
        payment_date = input("Enter new payment date (yyyy-mm-dd): ").strip()
        payment_mode = input("Enter new payment mode (cash/card/upi/netbanking/cheque): ").strip().lower()

        allowed_modes = {"cash", "card", "upi", "netbanking", "cheque"}
        if transaction_id <= 0:
            raise ValueError("Transaction id must be a positive integer.")
        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero.")
        if not payment_date or not payment_mode:
            raise ValueError("Payment date and mode are required.")
        if payment_mode not in allowed_modes:
            raise ValueError(f"Payment mode must be one of: {', '.join(sorted(allowed_modes))}")

        query = "UPDATE fees_transaction SET amount = %s, payment_date = %s, payment_mode = %s WHERE transaction_id = %s"
        values = (amount, payment_date, payment_mode, transaction_id)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Fee transaction not found.")
        else:
            conn.commit()
            print("Fee transaction updated.")
    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def delete_fee_transaction():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            transaction_id = int(input("Enter transaction id to delete: "))
        except ValueError:
            raise ValueError("Transaction ID must be a number.")
        
        query = "DELETE FROM fees_transaction WHERE transaction_id = %s"
        values = (transaction_id,)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Fee transaction not found.")
        else:
            conn.commit()
            print("Fee transaction deleted.")
    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()
