import typer
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.logging_config import logger

from bot.orders import OrderManager
from bot.validators import validate_order

from rich.console import Console
from rich.table import Table

app = typer.Typer()


def print_json_table(data: dict) -> None:
    console = Console()
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Field", style="cyan")
    table.add_column("Value")
    for key, value in data.items():
        table.add_row(str(key), str(value))
    console.print(table)


@app.command()
def order(
    symbol: str = typer.Option(..., help="Trading pair e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    type: str = typer.Option(..., help="MARKET, LIMIT, or STOP"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float | None = typer.Option(None, help="Required for LIMIT and STOP orders"),
    stop_price: float | None = typer.Option(None, help="Required for STOP orders"),
):
    """
    Place an order on Binance Futures Testnet.
    """

    order_data = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": type.upper(),
        "quantity": quantity,
    }

    if price is not None:
        order_data["price"] = price

    if stop_price is not None:
        order_data["stopPrice"] = stop_price

    try:
        validate_order(order_data)
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        typer.echo(f"Validation Error: {e}", err=True)
        raise typer.Exit(code=1)

    try:
        order_manager = OrderManager()
        result = order_manager.place_order(**order_data)
        print_json_table(result)
    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"Binance API/Network Error: {e}")
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        typer.echo(f"Unexpected Error: {e}", err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
