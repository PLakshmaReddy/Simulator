from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///trades.db'
db = SQLAlchemy(app)

class Trade(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    security = db.Column(db.String(80), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    side = db.Column(db.String(4), nullable=False) # Buy/Sell
    status = db.Column(db.String(20), default='Unmatched')

@app.route('/trades', methods=['POST'])
def submit_trade():
    data = request.get_json()

    # Input validation
    if not all(k in data for k in ('security', 'quantity', 'price', 'side')):
        return jsonify({'message': 'Missing data'}), 400
    if not isinstance(data['quantity'], int) or not isinstance(data['price'], (int, float)):
        return jsonify({'message': 'Invalid data types for quantity or price'}), 400

    new_trade = Trade(
        security=data['security'],
        quantity=data['quantity'],
        price=data['price'],
        side=data['side']
    )

    # Matching logic
    opposite_side = 'Sell' if data['side'] == 'Buy' else 'Buy'
    matching_trade = Trade.query.filter_by(
        security=data['security'],
        quantity=data['quantity'],
        price=data['price'],
        side=opposite_side,
        status='Unmatched'
    ).first()

    if matching_trade:
        new_trade.status = 'Matched'
        matching_trade.status = 'Matched'
        db.session.add(new_trade)
        db.session.commit()
        return jsonify({'message': 'Trade matched successfully', 'trade_id': new_trade.id}), 201
    else:
        db.session.add(new_trade)
        db.session.commit()
        return jsonify({'message': 'Trade submitted and is unmatched', 'trade_id': new_trade.id}), 201

@app.route('/trades', methods=['GET'])
def get_trades():
    trades = Trade.query.all()
    output = []
    for trade in trades:
        trade_data = {
            'id': trade.id,
            'security': trade.security,
            'quantity': trade.quantity,
            'price': trade.price,
            'side': trade.side,
            'status': trade.status
        }
        output.append(trade_data)
    return jsonify({'trades': output})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
