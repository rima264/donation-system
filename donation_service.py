"""Business Layer: the rules of the system.

It talks to the Data layer (repository) and uses Factory + Strategy,
but knows nothing about print() or input() (that's the UI's job).
"""
from business.payment_factory import PaymentFactory

MAX_DONATION = 10_000  # business rule


class DonationService:
    def __init__(self, repository):
        # The repository is passed in (not created here) -> easy to swap/test
        self._repo = repository

    def donate(self, donor: str, amount: float, method: str) -> dict:
        # --- Business rules ---
        if not donor.strip():
            raise ValueError("Donor name is required")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if amount > MAX_DONATION:
            raise ValueError(f"Amount can't exceed {MAX_DONATION} EGP")

        # Factory creates the right strategy object
        payment = PaymentFactory.create(method)

        # Strategy: same calls, different behaviour per method
        message = payment.pay(amount)
        fee = payment.fee(amount)

        record = {
            "donor": donor,
            "amount": amount,
            "method": method,
            "fee": fee,
            "net": round(amount - fee, 2),
        }
        self._repo.save(record)  # hand over to Data layer
        return {**record, "message": message}

    def total_net(self) -> float:
        return round(sum(d["net"] for d in self._repo.get_all()), 2)
