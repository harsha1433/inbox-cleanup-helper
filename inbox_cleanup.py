"""List example categories for organising email cleanup rules."""

CATEGORIES = [
    "newsletters",
    "receipts",
    "notifications",
    "promotions",
    "social updates",
    "travel bookings",
]


def main():
    print("Example email cleanup categories:")
    for category in CATEGORIES:
        print(f"- {category}")


if __name__ == "__main__":
    main()
