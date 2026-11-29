"""Entry point: wires the three layers together."""
from data.donation_repository import DonationRepository
from business.donation_service import DonationService
from presentation.cli import DonationCLI

if __name__ == "__main__":
    repo = DonationRepository()          # Data layer
    service = DonationService(repo)      # Business layer (uses data)
    cli = DonationCLI(service)           # Presentation layer (uses business)

    demo = [
        ("Mariam", 500, "card"),      # Strategy: card (2.5% fee)
        ("Ahmed", 1000, "cash"),      # Strategy: cash (no fee)
        ("Sara", 300, "wallet"),      # Strategy: wallet (1% fee)
        ("Omar", 20000, "cash"),      # rejected: above the limit
        ("Nada", 100, "bitcoin"),     # rejected: Factory doesn't know it
    ]
    cli.run(demo)
