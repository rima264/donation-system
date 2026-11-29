# Donation System: Layered Architecture + Factory + Strategy

A small Python project that demonstrates one architecture pattern and two design patterns.

## Patterns used and why

| Pattern | Type | Why we chose it |
|---|---|---|
| Layered Architecture | Architecture | Separates UI, business rules, and storage, so each part can change independently |
| Factory | Creational | Creates the right payment object from a simple name, so object creation lives in one place |
| Strategy | Behavioral | Each payment method has its own fee/behaviour, and we can add new ones without changing the service |

## Project structure

```
donation_system/
├── main.py                       # entry point, connects the layers
├── presentation/cli.py           # Presentation layer (output only)
├── business/
│   ├── donation_service.py       # Business layer (rules)
│   ├── payment_factory.py        # Factory pattern
│   └── payment_strategies.py     # Strategy pattern
└── data/donation_repository.py   # Data layer (storage)
```

Rule: each layer only talks to the one below it
(Presentation → Business → Data).

## How to run

Requirements: Python 3.8+ (no external libraries).

```bash
git clone <your-repo-url>
cd donation_system
python main.py
```

## Expected output

```
=== Donation System ===
[OK]    Mariam: Paid 500 EGP by credit card (fee 12.5, net 487.5)
[OK]    Ahmed: Paid 1000 EGP in cash (fee 0.0, net 1000.0)
[OK]    Sara: Paid 300 EGP by mobile wallet (fee 3.0, net 297.0)
[ERROR] Omar: Amount can't exceed 10000 EGP
[ERROR] Nada: Unknown payment method: bitcoin

Total net donations: 1784.5 EGP
```

## How to add a new payment method

1. Add a new class in `payment_strategies.py` that extends `PaymentStrategy`.
2. Register it in the `_methods` dictionary in `payment_factory.py`.

Nothing else changes.
