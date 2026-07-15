from bot.client import get_client


def place_order(symbol, side, order_type, quantity, price=None):
    """
    Place a MARKET or LIMIT order.
    Uses Binance client if API keys are available.
    Otherwise returns a simulated response.
    """

    client = get_client()

    # ----------------------------
    # Simulation Mode
    # ----------------------------
    if client is None:
        return {
            "orderId": "SIM-10001",
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "status": "SIMULATED",
            "executedQty": quantity,
            "avgPrice": price if price else "Market Price",
            "message": "Simulation mode (API not configured)"
        }

    # ----------------------------
    # Real Binance API
    # ----------------------------
    try:

        if order_type == "MARKET":

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        else:

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        return order

    except Exception as e:

        return {
            "error": str(e)
        }