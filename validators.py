def validate_quantity(quantity):
    """Ensure the quantity is a positive number."""
    try:
        q = float(quantity)
        if q <= 0:
            return False, "Quantity must be greater than zero."
        return True, q
    except ValueError:
        return False, "Invalid number format for quantity."

def validate_symbol(symbol):
    """Ensure the symbol is in uppercase (e.g., BTCUSDT)."""
    if not symbol.isalnum():
        return False, "Symbol must be alphanumeric (e.g., BTCUSDT)."
    return True, symbol.upper()