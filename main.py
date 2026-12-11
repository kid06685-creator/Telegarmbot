import os
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = '1337816082:AAHx5Vpwf51S6h11WgWEDSuSAQrJp6DROoc'

@app.route('/', methods=['POST'])
def webhook():
    return 'OK', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
