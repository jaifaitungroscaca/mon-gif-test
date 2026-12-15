import os
import requests
from flask import Flask, Response, request

app = Flask(__name__)

GIF_URL = "https://static2.klipy.com/ii/4e7bea9f7a3371424e6c16ebc93252fe/0c/99/3YXsMlf088t16HLB7.gif"

@app.route('/')
@app.route('/gif')
@app.route('/gif.gif')
def gif():
    r = requests.get(GIF_URL, timeout=10)
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    user_agent = request.user_agent.string
    data = {
        "content": f"Nouveau clic sur le GIF :\n```\nIP: {ip}\nUser-Agent: {user_agent}\n```"
    }
    requests.post("https://ptb.discord.com/api/webhooks/1581788535223095318/bJ8D2FqWvqyFGQ84rJpzT763kyzuxUewn78F1XWKfjYT3nDXhgiTawQIwz9rDqMUptIy", json=data)
    return Response(r.content, mimetype='image/gif')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)