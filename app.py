from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

orders = []
order_id_counter = 1
UNIT_PRICE = 300

# ----- 画面用のルート -----

@app.route('/')
def index():
    # 総合メニュー（各画面へのリンク）
    return render_template('index.html')

@app.route('/order')
def order_page():
    # 受注用端末の画面
    return render_template('order.html')

@app.route('/kitchen')
def kitchen_page():
    # 提供用端末の画面
    return render_template('kitchen.html')

# ----- API用のルート -----

@app.route('/api/status', methods=['GET'])
def get_status():
    pending_orders = [o for o in orders if o['status'] == 'pending']
    total_pending = sum(o['qty'] for o in pending_orders)
    return jsonify({
        'pending_orders': pending_orders,
        'total_pending': total_pending,
        'unit_price': UNIT_PRICE
    })

@app.route('/api/order', methods=['POST'])
def add_order():
    global order_id_counter
    data = request.json
    qty = data.get('qty', 1)
    
    new_order = {
        'id': f"No.{order_id_counter:03}",
        'qty': qty,
        'total_price': qty * UNIT_PRICE,
        'status': 'pending'
    }
    orders.append(new_order)
    order_id_counter += 1
    return jsonify({'success': True, 'order_id': new_order['id']})

@app.route('/api/complete/<order_id>', methods=['POST'])
def complete_order(order_id):
    for o in orders:
        if o['id'] == order_id:
            o['status'] = 'completed'
            break
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)