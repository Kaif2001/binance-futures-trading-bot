def validate_input(symbol, side, order_type, quantity, price):
    """
    Validate user input before placing an order.
    """

    if not symbol:
        raise ValueError("Symbol is required.")

    side = side.upper()
    order_type = order_type.upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT.")

    try:
        quantity = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a valid number.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if order_type == "LIMIT":

        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        try:
            price = float(price)
        except ValueError:
            raise ValueError("Price must be a valid number.")

        if price <= 0:
            raise ValueError("Price must be greater than zero.")