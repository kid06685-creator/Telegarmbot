import os
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = '1337816082:AAHx5Vpwf51S6h11WgWEDSuSAQrJp6DROoc'

@app.route('/', methods=['POST'])
def webhook():

    return 'OK', 200[User 0001]
