# Domain models for stock information
class Stock:
    def __init__(self, symbol: str, name: str, current_price: float, historical_prices: list, headquarters: str):
        self.symbol = symbol
        self.name = name
        self.current_price = current_price
        self.historical_prices = historical_prices
        self.headquarters = headquarters

    def __repr__(self):
        return f"<Stock(symbol={self.symbol}, name={self.name}, current_price={self.current_price}, headquarters={self.headquarters})>"