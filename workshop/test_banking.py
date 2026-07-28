import pytest
from banking import (
    receive_contribution,
    calculate_interest,
    categorise_transaction,
    transfer_funds,
    apply_transaction,
    reset_applied_transactions,
    process_batch_transactions,
)


# =============================================================================
# Tests for Function 1: Receive Contribution
#
# This first set of tests is laid out for you as an example.
# Read the docstring in banking.py, then fill in each test body.
# =============================================================================

class TestReceiveContribution:

    def test_deposit_into_account_with_existing_balance(self):
        pass

    def test_deposit_into_account_with_zero_balance(self):
        pass

    def test_negative_balance_raises_value_error(self):
        pass

    def test_zero_contribution_raises_value_error(self):
        pass

    def test_negative_contribution_raises_value_error(self):
        pass


# =============================================================================
# Tests for Function 2: Calculate Interest
#
# Read the docstring, then write your own tests. Aim for 5-6 test cases.
# =============================================================================

class TestCalculateInterest:
    pass


# =============================================================================
# Tests for Function 3: Categorise Transaction
#
# Read the docstring, then write your own tests. Aim for 6 test cases.
# =============================================================================

class TestCategoriseTransaction:
    pass


# =============================================================================
# Tests for Function 4: Transfer Funds
#
# Read the docstring, then write your own tests. Aim for 5-6 test cases.
# =============================================================================

class TestTransferFunds:
    pass


# =============================================================================
# Tests for Function 5: Apply Transaction (Idempotency)
#
# Read the docstring, then write your own tests. Aim for 5-6 test cases.
# Hint: use reset_applied_transactions() in a setup method to isolate tests.
# =============================================================================

class TestApplyTransaction:
    pass


# =============================================================================
# Tests for Function 6: Process Batch Transactions
#
# Read the docstring, then write your own tests. Aim for 5-6 test cases.
# =============================================================================

class TestProcessBatchTransactions:
    pass
