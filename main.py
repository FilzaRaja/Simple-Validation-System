import tkinter as tk
from tkinter import ttk, messagebox


def calculate_card_checksum(card_number):
    """Return the Luhn checksum remainder for a numeric card-number string."""
    total_sum = 0
    for i in range(len(card_number) - 1, -1, -1):
        digit = int(card_number[i])
        if (len(card_number) - i) % 2 == 0:
            digit *= 2
            if digit > 9:
                digit -= 9
        total_sum += digit
    return total_sum % 10


def luhn_algorithm(card_number):
    """Return True when the supplied number passes the Luhn checksum."""
    return calculate_card_checksum(card_number) == 0


def calculate_isbn_checksum(isbn):
    """Return the ISBN-13 weighted-sum remainder."""
    total_sum = 0
    for i, character in enumerate(isbn):
        digit = int(character)
        total_sum += digit if i % 2 == 0 else digit * 3
    return total_sum % 10


def authenticate_isbn(isbn):
    """Return True when the ISBN-13 checksum passes."""
    return calculate_isbn_checksum(isbn) == 0


def calculate_upc_checksum(upc):
    """Return the check-digit contribution needed to complete a UPC-A."""
    total_sum = 0
    for i, character in enumerate(upc):
        digit = int(character)
        total_sum += digit * 3 if i % 2 == 0 else digit
    return (10 - total_sum % 10) % 10


def authenticate_upc(upc):
    """Return True when the complete UPC-A weighted sum is divisible by 10."""
    return calculate_upc_checksum(upc) == 0


def validate_digits(value, label, expected_length=None):
    value = value.strip()
    if not value:
        raise ValueError(f"{label} is required.")
    if not value.isdigit():
        raise ValueError(f"{label} must contain digits only.")
    if expected_length is not None and len(value) != expected_length:
        raise ValueError(f"{label} must contain exactly {expected_length} digits.")
    return value


def authenticate():
    # Clear old results before validating the new inputs.
    card_result.set("")
    isbn_result.set("")
    upc_result.set("")

    try:
        card_number = validate_digits(card_entry.get(), "Card number")
        isbn = validate_digits(isbn_entry.get(), "ISBN-13", 13)
        upc = validate_digits(upc_entry.get(), "UPC-A", 12)

        card_result.set(
            "Luhn checksum: valid" if luhn_algorithm(card_number)
            else "Luhn checksum: invalid"
        )
        isbn_result.set(
            "ISBN-13 checksum: valid" if authenticate_isbn(isbn)
            else "ISBN-13 checksum: invalid"
        )
        upc_result.set(
            "UPC-A checksum: valid" if authenticate_upc(upc)
            else "UPC-A checksum: invalid"
        )
    except ValueError as error:
        messagebox.showerror("Input error", str(error))


# GUI setup
root = tk.Tk()
root.title("Simple Validation System")
root.resizable(False, False)

style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass

main_frame = ttk.Frame(root, padding=18)
main_frame.grid(row=0, column=0, sticky="nsew")

ttk.Label(
    main_frame,
    text="Simple Validation System",
    font=("Helvetica", 16, "bold")
).grid(row=0, column=0, columnspan=2, pady=(0, 16))

ttk.Label(main_frame, text="Card number (Luhn checksum):").grid(
    row=1, column=0, padx=8, pady=8, sticky="e"
)
card_entry = ttk.Entry(main_frame, width=28)
card_entry.grid(row=1, column=1, padx=8, pady=8)

ttk.Label(main_frame, text="ISBN-13:").grid(
    row=2, column=0, padx=8, pady=8, sticky="e"
)
isbn_entry = ttk.Entry(main_frame, width=28)
isbn_entry.grid(row=2, column=1, padx=8, pady=8)

ttk.Label(main_frame, text="UPC-A:").grid(
    row=3, column=0, padx=8, pady=8, sticky="e"
)
upc_entry = ttk.Entry(main_frame, width=28)
upc_entry.grid(row=3, column=1, padx=8, pady=8)

ttk.Button(
    main_frame,
    text="Validate identifiers",
    command=authenticate
).grid(row=4, column=0, columnspan=2, pady=16)

card_result = tk.StringVar()
isbn_result = tk.StringVar()
upc_result = tk.StringVar()

for row, result_var in enumerate(
    (card_result, isbn_result, upc_result), start=5
):
    ttk.Label(
        main_frame,
        textvariable=result_var,
        font=("Helvetica", 10, "bold")
    ).grid(row=row, column=0, columnspan=2, pady=4)

ttk.Label(
    main_frame,
    text="Checksum validation only; this does not verify an account or transaction.",
    wraplength=390,
    foreground="#555555"
).grid(row=8, column=0, columnspan=2, pady=(14, 0))

root.mainloop()
