VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP"}


def validate_order(order) -> None:
    validate_symbol(order.get("symbol"))
    validate_side(order.get("side"))
    validate_order_type(order.get("type"))
    validate_quantity(order.get("quantity"))
    if order.get("type") in ("LIMIT", "STOP"):
        validate_limit_price(order.get("price"))
    if order.get("type") == "STOP":
        validate_stop_price(order.get("stopPrice"))


def validate_symbol(symbol: str | None) -> None:
    if symbol is None:
        raise ValueError("Symbol is required")

    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT-M futures pairs are supported")


def validate_side(side: str | None) -> None:
    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type: str | None) -> None:
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET, LIMIT or STOP")


def validate_quantity(quantity: float | None) -> None:
    if quantity is None:
        raise ValueError("Quantity is required")
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


def validate_limit_price(price: float | None) -> None:
    if price is None:
        raise ValueError("LIMIT orders require price")
    if price <= 0:
        raise ValueError("Price must be greater than 0")


def validate_stop_price(price: float | None) -> None:
    if price is None:
        raise ValueError("STOP orders require stopPrice")
    if price <= 0:
        raise ValueError("Stop price must be greater than 0")
