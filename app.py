import os
from datetime import datetime, timedelta

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'yonariq-dev-secret-change-in-production')

MOCK_TAXIS = [
    {'id': 1, 'lat': 40.9120, 'lng': 69.6350, 'eta': '2 дақ', 'dist': '0.3 км', 'driver': 'Азиз К.'},
    {'id': 2, 'lat': 40.9090, 'lng': 69.6310, 'eta': '4 дақ', 'dist': '0.7 км', 'driver': 'Бобур М.'},
    {'id': 3, 'lat': 40.9140, 'lng': 69.6380, 'eta': '5 дақ', 'dist': '1.1 км', 'driver': 'Санжар Т.'},
    {'id': 4, 'lat': 40.9070, 'lng': 69.6360, 'eta': '7 дақ', 'dist': '1.4 км', 'driver': 'Улугбек А.'},
]

MOCK_HISTORY = [
    {
        'id': '1',
        'date': '28 июн, 2026',
        'from': 'Ёнариқ МФЙ',
        'to': 'Оҳангарон маркази',
        'price': '12 000 сўм',
    },
    {
        'id': '2',
        'date': '25 июн, 2026',
        'from': 'Оҳангарон вокзали',
        'to': 'Тошкент йўли, 45-уй',
        'price': '18 500 сўм',
    },
]

orders = {}


def auth_user():
    auth = request.headers.get('Authorization', '')
    if auth.startswith('Bearer '):
        return {'id': 1, 'name': 'Sardor Toshmatov', 'phone': '+998 90 123 45 67'}
    return None


@app.get('/health')
def health():
    return jsonify({'status': 'ok', 'service': 'YonariqBackend'})


@app.post('/auth/login')
def login():
    data = request.get_json(silent=True) or {}
    phone = data.get('phone', '+998 90 123 45 67')
    return jsonify({
        'token': 'mock-jwt-token',
        'user': {
            'id': 1,
            'name': 'Sardor Toshmatov',
            'phone': phone,
            'type': 'passenger',
        },
    })


@app.post('/auth/register')
def register():
    data = request.get_json(silent=True) or {}
    return jsonify({
        'token': 'mock-jwt-token',
        'user': {
            'id': 2,
            'name': data.get('fullName', 'Yangi foydalanuvchi'),
            'phone': data.get('phone', ''),
            'type': 'driver' if data.get('isDriver') else 'passenger',
        },
    })


@app.post('/auth/logout')
def logout():
    return jsonify({'success': True})


@app.get('/taxi/nearby')
def taxi_nearby():
    taxi_type = request.args.get('type', 'male')
    return jsonify({'taxis': MOCK_TAXIS, 'type': taxi_type})


@app.post('/taxi/order')
def taxi_create_order():
    data = request.get_json(silent=True) or {}
    order_id = f'order_{len(orders) + 1}'
    orders[order_id] = {
        'id': order_id,
        'status': 'coming',
        'eta': 3,
        'createdAt': datetime.utcnow().isoformat(),
        **data,
    }
    return jsonify(orders[order_id])


@app.get('/taxi/order/<order_id>')
def taxi_get_order(order_id):
    order = orders.get(order_id)
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    return jsonify(order)


@app.post('/taxi/order/<order_id>/cancel')
def taxi_cancel_order(order_id):
    if order_id in orders:
        orders[order_id]['status'] = 'cancelled'
    return jsonify({'success': True, 'id': order_id})


@app.post('/taxi/price')
def taxi_price():
    return jsonify({'price': 15000, 'currency': 'UZS', 'distance': '3.2 км'})


@app.get('/delivery/restaurants')
def delivery_restaurants():
    return jsonify({
        'restaurants': [
            {'id': 1, 'name': 'Oshxona', 'rating': 4.8},
            {'id': 2, 'name': 'Milliy taomlar', 'rating': 4.6},
        ]
    })


@app.post('/delivery/order')
def delivery_order():
    return jsonify({'id': 'delivery_1', 'status': 'pending'})


@app.get('/market/categories')
def market_categories():
    return jsonify({'categories': ['Oziq-ovqat', 'Ichimliklar', 'Maishiy buyumlar']})


@app.get('/market/products')
def market_products():
    category = request.args.get('category')
    return jsonify({
        'category': category,
        'products': [
            {'id': 1, 'name': 'Sut 1L', 'price': 12000},
            {'id': 2, 'name': 'Non', 'price': 4000},
        ],
    })


@app.post('/market/order')
def market_order():
    return jsonify({'id': 'market_1', 'status': 'pending'})


@app.get('/user/profile')
def user_profile():
    user = auth_user()
    if not user:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify({
        **user,
        'rating': '4.9',
        'trips': 24,
    })


@app.put('/user/profile')
def user_update_profile():
    data = request.get_json(silent=True) or {}
    return jsonify({'success': True, **data})


@app.get('/user/history')
def user_history():
    return jsonify({'trips': MOCK_HISTORY})


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.getenv('FLASK_DEBUG', '0') == '1')
