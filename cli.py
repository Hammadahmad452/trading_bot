import click
import os
from bot.logging_config import setup_logging
from bot.orders import execute_bot_order


setup_logging()

@click.command()
@click.option('--symbol', required=True, help='Trading symbol, e.g., BTCUSDT')
@click.option('--side', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side (BUY or SELL)')
@click.option('--type', 'order_type', required=True, type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), help='Order type (MARKET or LIMIT)')
@click.option('--quantity', required=True, help='Quantity of the asset to trade')
@click.option('--price', help='Price for LIMIT orders (Required if type is LIMIT)')
def main(symbol, side, order_type, quantity, price):
    """🤖 Simplified Binance Futures Testnet Trading Bot CLI Tool"""
    
    api_key = os.getenv("BINANCE_API_KEY", "YOUR_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET", "YOUR_TESTNET_API_SECRET")
    
    if api_key == "YOUR_TESTNET_API_KEY" or api_secret == "YOUR_TESTNET_API_SECRET":
        click.secho("\n[!] WARNING: Running with placeholder credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables.", fg="yellow")

    click.echo("\n--- Order Request Summary ---")
    click.echo(f"Symbol: {symbol.upper()}")
    click.echo(f"Side: {side.upper()}")
    click.echo(f"Type: {order_type.upper()}")
    click.echo(f"Quantity: {quantity}")
    if price:
        click.echo(f"Price: {price}")
    click.echo("-----------------------------\n")

    success, response = execute_bot_order(api_key, api_secret, symbol, side, order_type, quantity, price)

    if success:
        click.secho(" SUCCESS: Order processed by Binance Testnet!", fg="green", bold=True)
        click.echo(f"Order ID: {response.get('orderId')}")
        click.echo(f"Status: {response.get('status')}")
        click.echo(f"Executed Qty: {response.get('executedQty')}")
        click.echo(f"Avg Price: {response.get('avgPrice', 'N/A')}")
    else:
        click.secho(" FAILURE: Order could not be placed.", fg="red", bold=True)
        click.echo(f"Error Details: {response}")

if __name__ == '__main__':
    main()