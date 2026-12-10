# Simple Validation System

A Python desktop application that demonstrates checksum-based validation for three types of numeric identifiers: payment-card number strings using the Luhn algorithm, ISBN-13 identifiers, and UPC-A identifiers. The project was developed for a second-semester Discrete Structures course.

The application connects discrete mathematics concepts—especially modular arithmetic, weighted sums, divisibility, and check digits—to practical validation examples.

## Project details

- **Course:** Discrete Structures
- **Semester:** Second semester
- **Contributors:** Filza Raja and Aimen Durrani
- **Language:** Python
- **GUI:** Tkinter (`ttk`)

## Features

- Luhn checksum calculation for card-number strings.
- ISBN-13 checksum calculation using alternating weights of 1 and 3.
- UPC-A checksum calculation using alternating weights of 3 and 1.
- Tkinter interface with separate input fields and result messages.
- Input checks for empty, non-numeric, and incorrectly sized identifiers.

## Algorithms

| Identifier | Checksum method | Validation condition |
|---|---|---|
| Card-number string | Luhn algorithm | Transformed digit sum is divisible by 10 |
| ISBN-13 | Alternating weights 1, 3 | Weighted sum is divisible by 10 |
| UPC-A | Alternating weights 3, 1 | Weighted sum is divisible by 10 |

## Important distinction

This application checks checksum structure only. A passing card-number checksum does **not** establish that a card is genuine, active, issued by Visa or Mastercard, belongs to a particular person, or is authorised for a transaction. It is not a payment-processing or fraud-detection system.

## Requirements

- Python 3.9 or later
- Tkinter (usually included with standard Python installations; some Linux distributions package it separately)

There are no third-party Python packages required by the application.

## Run locally

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Simple-Validation-System.git
cd Simple-Validation-System
```

Run the application:

```bash
python main.py
```

On some Linux systems, install the Tkinter package through your distribution's package manager if it is not already available.

## Repository structure

```text
Simple-Validation-System/
├── README.md
├── main.py
├── requirements.txt
├── .gitignore
├── docs/
│   ├── Project-Documentation.docx
│   └── simple_validation_flowchart.png
└── screenshots/
    └── README.md
```

## Documentation

The `docs/` folder contains the project documentation and a standalone application workflow flowchart.

## Limitations and possible extensions

- Add unit tests with known valid and invalid examples.
- Improve field-specific error messages and accessibility.
- Add additional format checks for card-number prefixes if network identification is required.
- Keep checksum validation separate from issuer, account, and transaction verification.

## Credits

Developed by **Filza Raja** and **Aimen Durrani** as a second-semester Discrete Structures project.
