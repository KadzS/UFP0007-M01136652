from loan import Loan  # pyright: ignore[reportMissingImports]

# Create a sample loan
loan1 = Loan(
    "L001",
    "E001",
    "Jane Doe",
    "2026-11-25",
    "2026-12-02"
)

# Display loan information
print(loan1.get_info())

# Mark the equipment as returned
loan1.mark_returned()

# Display the updated loan information
print("\nAfter returning the equipment:")
print(loan1.get_info())