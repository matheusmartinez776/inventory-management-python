# Inventory Management System with Python

[![CI](https://github.com/matheusmartinez776/inventory-management-python/actions/workflows/ci.yml/badge.svg)](https://github.com/matheusmartinez776/inventory-management-python/actions/workflows/ci.yml)

An educational inventory management project based on the 2024 Integrated Innovation Project in Systems Analysis and Development at Anhanguera University.

## Features

- Product registration and lookup by ID
- Categories, prices and warehouse locations
- Stock receipts and withdrawals with availability checks
- Transaction history and inventory reports

## Run locally

Requires Python 3.10+; no external dependencies.

```sh
python main.py
python -m unittest discover -s tests -v
```

The demo registers ten keyboards, receives five and withdraws three. Expected final stock: 12 units, valued at 960.00.

## Structure

- `inventory.py`: product, category, movement and inventory classes
- `main.py`: sample workflow
- `tests/test_inventory.py`: eight automated unit tests

## Academic provenance and limitations

Adapted with AI assistance from the Python examples in the 2024 academic report (pages 7–10). Original Portuguese class names and list-based data model are retained. Added input validation, duplicate ID checks, decimal prices, stock valuation and unit tests. Data is stored in memory and is lost when the program exits. Purchasing approvals and invoice validation were described in the original use-case model but are not implemented here. This is a learning project, not a production inventory system.

## Continuous integration

GitHub Actions runs the project checks on pushes and pull requests. See the linked workflow for actual results. A configured workflow does not imply passing tests.
