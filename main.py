from flask import Flask, request, jsonify
from threading import Thread
from process_data import receive_webhook

app = Flask(__name__)
@app.route('/webhook', methods=['POST'])
def webhook_receiver():
    data = request.json
    print("Received webhook data:", data)
    t = Thread(target=send_data, args=(data, ))
    t.start()
    return jsonify()
@app.route('/webhook', methods=['GET'])
def get_responcer():
    return jsonify()
def send_data(data):
    account = data['data']['account']
    description = data['data']['statementItem']['description']
    amount = data['data']['statementItem']['amount']
    currency_code = data['data']['statementItem']['currencyCode']
    print('DEBUG', account, description, amount, currency_code)
    receive_webhook(account, description, amount, currency_code)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')