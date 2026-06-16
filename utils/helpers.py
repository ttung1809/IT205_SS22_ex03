def formart_currency(amount):
    return f"{amount:,.0f} VND"

def print_header(title):
    print(f"\n{'=' * 20}")
    print(title)
    print(f"{'=' * 20}")