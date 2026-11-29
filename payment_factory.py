"""Factory Pattern.

The factory decides WHICH payment object to create from a simple string.
The caller never writes `CardPayment()` directly, so object creation
lives in one place only.
"""
from business.payment_strategies import (
    PaymentStrategy,
    CashPayment,
    CardPayment,
    WalletPayment,
)


class PaymentFactory:
    # Map: name -> class that should be created
    _methods = {
        "cash": CashPayment,
        "card": CardPayment,
        "wallet": WalletPayment,
    }

    @staticmethod
    def create(method: str) -> PaymentStrategy:
        cls = PaymentFactory._methods.get(method.lower())
        if cls is None:
            raise ValueError(f"Unknown payment method: {method}")
        return cls()  # create and return a new object
