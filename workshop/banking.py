from dataclasses import dataclass


# =============================================================================
# Function 1: Receive Contribution (Easy)
# =============================================================================

def receive_contribution(current_balance: int, contribution: int) -> int:
    """
    Deposit a contribution into a bank account and return the updated balance.

    The current balance must be non-negative and the contribution must be
    strictly positive. A zero or negative contribution is not considered valid.

    Args:
        current_balance: The account's existing balance. Must be >= 0.
        contribution: The amount to deposit. Must be > 0.

    Returns:
        The new account balance after the deposit.

    Raises:
        ValueError: If the current balance is negative or the contribution
            is not positive.
    """
    if current_balance < 0:
        raise ValueError("Current balance cannot be negative")
    if contribution <= 0:
        raise ValueError("Contribution must be positive")
    return current_balance + contribution


# =============================================================================
# Function 2: Calculate Interest (Easy-Medium)
# =============================================================================

def calculate_interest(balance: float, rate: float, years: int) -> float:
    """
    Calculate simple interest earned on a savings account.

    Uses the formula: interest = balance * (rate / 100) * years.
    The result is rounded to 2 decimal places.

    Args:
        balance: The account balance to earn interest on. Must be >= 0.
        rate: The annual interest rate as a percentage (e.g. 5.5 for 5.5%).
            Must be between 0 and 100 inclusive.
        years: The number of years to calculate interest for. Must be > 0.

    Returns:
        The interest earned, rounded to 2 decimal places.

    Raises:
        ValueError: If balance is negative, rate is outside 0-100, or years
            is not positive.
    """
    if balance < 0:
        raise ValueError("Balance cannot be negative")
    if rate < 0 or rate > 100:
        raise ValueError("Rate must be between 0 and 100")
    if years <= 0:
        raise ValueError("Years must be a positive integer")
    return round(balance * (rate / 100) * years, 2)


# =============================================================================
# Function 3: Categorise Transaction (Medium)
# =============================================================================

def categorise_transaction(amount) -> str:
    """
    Categorise a transaction amount into a human-readable label.

    Positive amounts are categorised as "credit", negative as "debit", and
    zero as "zero". Amounts exceeding 10,000 in either direction are
    prefixed with "large" (i.e. "large credit" or "large debit"). The
    boundary value of exactly 10,000 or -10,000 is NOT considered large.

    Args:
        amount: The transaction amount. Must be an int or float.

    Returns:
        One of: "zero", "credit", "debit", "large credit", "large debit".

    Raises:
        TypeError: If amount is not a numeric type (int or float).
    """
    if not isinstance(amount, (int, float)):
        raise TypeError("Amount must be a number")
    if amount == 0:
        return "zero"
    if amount > 10000:
        return "large credit"
    if amount < -10000:
        return "large debit"
    if amount > 0:
        return "credit"
    return "debit"


# =============================================================================
# Function 4: Transfer Funds (Medium-Hard)
# =============================================================================

def transfer_funds(
    sender: dict, receiver: dict, amount: float
) -> tuple[dict, dict]:
    """
    Transfer funds between two accounts.

    Each account is a dictionary with keys "name" (str) and "balance" (float).
    The full transfer amount is credited to the receiver. For transfers
    exceeding 50,000, a 0.1% fee is charged to the sender on top of the
    transfer amount — the sender's balance is reduced by the transfer amount
    plus the fee, while the receiver only receives the transfer amount.

    The original account dictionaries are not modified; new dictionaries are
    returned with updated balances.

    Args:
        sender: The sending account, e.g. {"name": "Alice", "balance": 100000}.
        receiver: The receiving account.
        amount: The amount to transfer. Must be > 0.

    Returns:
        A tuple of (updated_sender, updated_receiver) dictionaries.

    Raises:
        ValueError: If amount is not positive, or if the sender has
            insufficient funds to cover the transfer (including any fee).
    """
    if amount <= 0:
        raise ValueError("Transfer amount must be positive")

    fee = amount * 0.001 if amount > 50000 else 0.0
    total_deducted = amount + fee

    if sender["balance"] < total_deducted:
        raise ValueError("Insufficient funds")

    updated_sender = {**sender, "balance": sender["balance"] - total_deducted}
    updated_receiver = {**receiver, "balance": receiver["balance"] + amount}
    return updated_sender, updated_receiver


# =============================================================================
# Function 5: Apply Transaction (Hard)
# =============================================================================

_applied_transactions: dict[str, dict] = {}


def apply_transaction(
    idempotency_key: str, account_balance: float, amount: float
) -> dict:
    """
    Apply a transaction to an account balance using an idempotency key.

    If a transaction with the same idempotency key has already been applied,
    the original result is returned and the balance is not modified again.
    This guarantees that callers can safely retry the same request without
    the transaction being applied more than once.

    On first call for a given key, the amount is added to the account balance
    (positive for credits, negative for debits). The result is stored
    internally so that subsequent calls with the same key return the same
    result regardless of the arguments passed.

    Args:
        idempotency_key: A unique string identifier for this transaction.
            Must be non-empty.
        account_balance: The current account balance.
        amount: The transaction amount (positive to credit, negative to debit).
            Must not be zero.

    Returns:
        A dict with:
          - "idempotency_key": The key that was used.
          - "previous_balance": The balance before the transaction.
          - "new_balance": The balance after the transaction.
          - "amount": The transaction amount that was applied.

    Raises:
        ValueError: If the idempotency key is empty or the amount is zero.
    """
    if not idempotency_key:
        raise ValueError("Idempotency key must not be empty")
    if amount == 0:
        raise ValueError("Amount must not be zero")

    if idempotency_key in _applied_transactions:
        return _applied_transactions[idempotency_key]

    result = {
        "idempotency_key": idempotency_key,
        "previous_balance": account_balance,
        "new_balance": account_balance + amount,
        "amount": amount,
    }
    _applied_transactions[idempotency_key] = result
    return result


def reset_applied_transactions() -> None:
    """Clear all stored transactions. Intended for use in tests."""
    _applied_transactions.clear()


# =============================================================================
# Function 6: Process Batch Transactions (Hard)
# =============================================================================

def process_batch_transactions(
    opening_balance: float, transactions: list[dict]
) -> dict:
    """
    Apply a list of transactions to an opening balance and return a summary.

    Each transaction is a dict with "type" (either "credit" or "debit") and
    "amount" (a positive float). Transactions are applied in order: credits
    increase the balance, debits decrease it.

    Invalid transactions are silently skipped rather than raising an error.
    A transaction is considered invalid if its type is not "credit" or "debit",
    or its amount is zero or negative. A debit that would cause the balance
    to drop below zero is also skipped.

    Args:
        opening_balance: The starting balance. Must be >= 0.
        transactions: A list of transaction dicts,
            e.g. [{"type": "credit", "amount": 500.0}, ...].

    Returns:
        A summary dict containing:
          - "opening_balance": The original starting balance.
          - "closing_balance": The balance after all transactions.
          - "total_credits": Sum of all applied credit amounts.
          - "total_debits": Sum of all applied debit amounts.
          - "transactions_processed": Count of successfully applied transactions.
          - "transactions_skipped": Count of skipped transactions.

    Raises:
        ValueError: If the opening balance is negative.
    """
    if opening_balance < 0:
        raise ValueError("Opening balance cannot be negative")

    balance = opening_balance
    total_credits = 0.0
    total_debits = 0.0
    processed = 0
    skipped = 0

    for txn in transactions:
        txn_type = txn.get("type")
        amount = txn.get("amount", 0)

        if txn_type not in ("credit", "debit") or amount <= 0:
            skipped += 1
            continue

        if txn_type == "credit":
            balance += amount
            total_credits += amount
            processed += 1
        elif txn_type == "debit":
            if balance - amount < 0:
                skipped += 1
                continue
            balance -= amount
            total_debits += amount
            processed += 1

    return {
        "opening_balance": opening_balance,
        "closing_balance": balance,
        "total_credits": total_credits,
        "total_debits": total_debits,
        "transactions_processed": processed,
        "transactions_skipped": skipped,
    }
