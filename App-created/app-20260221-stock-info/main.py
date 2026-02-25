from flask import Flask, jsonify
from services.stock_service import StockService

app = Flask(__name__)

@app.route('/api/stocks/<string:symbol>', methods=['GET'])
def get_stock(symbol):
    try:
        stock = StockService.get_stock_info(symbol)
        return jsonify({
            'stock_name': stock.name,
            'current_price': stock.current_price,
            'headquarters': stock.headquarters,
            'historical_prices': stock.historical_prices
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)