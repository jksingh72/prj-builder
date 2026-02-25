from .models import Stock
import requests

class StockService:
    BASE_URL = 'https://query1.finance.yahoo.com/v7/finance'

    @staticmethod
    def get_stock_info(symbol: str) -> Stock:
        response = requests.get(f'{StockService.BASE_URL}/quote', params={'symbols': symbol})
        data = response.json()
        stock_data = data['quoteResponse']['result'][0]

        return Stock(
            symbol=stock_data['symbol'],
            name=stock_data['longName'],
            current_price=stock_data['regularMarketPrice'],
            historical_prices=[],  # Placeholder: No historical data fetching
            headquarters=stock_data['address1']
        )