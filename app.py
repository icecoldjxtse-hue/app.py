from flask import Flask, request, jsonify
from instagrapi import Client
import os

app = Flask(__name__)
cl = Client()
cl.login(os.environ['jivoVFX'], os.environ['W@chtw00rd#@!'])

@app.route('/send-dm', methods=['POST'])
def send_dm():
    data = request.json
    user_id = cl.user_id_from_username(data['username'])
    cl.direct_send(data['message'], [user_id])
    return jsonify({'status': 'sent'})

@app.route('/check-replies', methods=['GET'])
def check_replies():
    threads = cl.direct_threads(amount=20)
    replies = []
    for t in threads:
        msg = t.messages[0]
        if msg.user_id != cl.user_id:
            replies.append({'username': t.users[0].username, 'message': msg.text})
    return jsonify(replies)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
