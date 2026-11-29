"""Strategy Pattern.

Each payment method is a separate class with the SAME method name (pay).
The service doesn't care which one it gets - it just calls pay().
Adding a new payment method = adding a new class, no changes elsewhere.
"""
from abc import ABC, abstractmethod


class PaymentStrategy(ABC):
    """Common interface (contract) for all payment methods."""

    @abstractmethod
    def pay(self, amount: float) -> str:
        ...

    @abstractmethod
    def fee(self, amount: float) -> float:
        """Each method has its own way of calculating fees."""
        ...


class CashPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"Paid {amount} EGP in cash"

    def fee(self, amount: float) -> float:
        return 0.0  # no fees for cash


class CardPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"Paid {amount} EGP by credit card"

    def fee(self, amount: float) -> float:
        return round(amount * 0.025, 2)  # 2.5% fee


class WalletPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"Paid {amount} EGP by mobile wallet"

    def fee(self, amount: float) -> float:
        return round(amount * 0.01, 2)  # 1% fee
