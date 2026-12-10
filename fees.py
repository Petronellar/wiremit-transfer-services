
# Transfer fee calculation

MINIMUM_AMOUNT_CENTS = 1000
MAXIMUM_AMOUNT_CENTS = 100000
MINIMUM_FEE_CENTS = 200


def calculate_fee(amount_cents):
    """
    Calculate a transfer fee of 3%,
    with a minimum fee of $2.
    """

    if amount_cents < MINIMUM_AMOUNT_CENTS:
        raise ValueError("Minimum transfer amount is $10.")

    if amount_cents > MAXIMUM_AMOUNT_CENTS:
        raise ValueError("Maximum transfer amount is $1,000.")

    # Calculate 3%, rounded to the nearest cent
    percentage_fee = (amount_cents * 3 + 50) // 100

    # Apply the minimum fee of $2
    fee_cents = max(percentage_fee, MINIMUM_FEE_CENTS)

    return fee_cents


if __name__ == "__main__":
    test_amounts = [1000, 10000, 50000, 100000]

    print("TRANSFER FEE TESTS")

    for amount in test_amounts:
        fee = calculate_fee(amount)

        print(
            f"Transfer: ${amount / 100:.2f} | "
            f"Fee: ${fee / 100:.2f}"
        )
