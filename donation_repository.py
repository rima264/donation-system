"""Data Layer: the ONLY place that knows how donations are stored.

It has no business rules and knows nothing about the user interface.
Here we store in a Python list, but we could swap it for SQL or a file
without touching the other layers.
"""


class DonationRepository:
    def __init__(self):
        # In-memory "database"
        self._donations = []

    def save(self, donation: dict) -> None:
        """Store one donation record."""
        self._donations.append(donation)

    def get_all(self) -> list:
        """Return a copy so outside code can't modify our storage directly."""
        return list(self._donations)
