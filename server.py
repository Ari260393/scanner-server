from flask import Flask, request, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)

latest_data = []
last_update = ""

@app.route("/")
def home():
    html = """
    <html>
    <head>
        <meta http-equiv="refresh" content="5">
        <style>
            body { font-family: Arial; background:#111; color:white; text-align:center; }
            table { margin:auto; margin-top:20px; border-collapse:collapse; }
            th, td { padding:10px 18px; font-size:18px; }
            th { color:#00ff99; border-bottom:1px solid #333; }
            tr { border-bottom:1px solid #222; }
            .green { color:#00ff99; }
            .red { color:#ff4d4d; }
        </style>
    </head>
    <body>
        <h1>🔴 LIVE TOP 3</h1>
        <table>
            <tr>
                <th>Symbol</th>
                <th>Change %</th>
                <th>Last</th>
                <th>Volume</th>
                <th>MktCap</th>
                <th>Float</th>
            </tr>
            {% for s in stocks %}
            <tr>
                <td>{{ s.symbol }}</td>
                <td class="{{ 'green' if s.percent >= 0 else 'red' }}">
                    {{ "%.2f"|format(s.percent) }}%
                </td>
                <td>{{ "%.2f"|format(s.last) }}</td>
                <td>{{ "{:,}".format(s.volume) }}</td>
                <td>{{ s.mcap }}</td>
                <td>{{ s.float }}</td>
            </tr>
            {% endfor %}
        </table>
        <p>Updated: {{ time }}</p>
    </body>
    </html>
    """
    return render_template_string(html, stocks=latest_data, time=last_update)

@app.route("/update", methods=["POST"])
def update():
    global latest_data, last_update

    data = request.json
    latest_data = data.get("stocks", [])
    last_update = datetime.now().strftime("%H:%M:%S")

    return jsonify({"status": "ok"})

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)