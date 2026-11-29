"""Presentation Layer: talks to the user only.

No rules and no storage here - it asks the service to do the work
and prints whatever comes back.
"""


class DonationCLI:
    def __init__(self, service):
        self._service = service

    def run(self, demo_inputs):
        """Runs a list of (donor, amount, method) so the demo is repeatable."""
        print("=== Donation System ===")
        for donor, amount, method in demo_inputs:
            try:
                result = self._service.donate(donor, amount, method)
                print(f"[OK]    {donor}: {result['message']} "
                      f"(fee {result['fee']}, net {result['net']})")
            except ValueError as e:
                # Business layer rejected the request; UI just shows the message
                print(f"[ERROR] {donor}: {e}")
        print(f"\nTotal net donations: {self._service.total_net()} EGP")
