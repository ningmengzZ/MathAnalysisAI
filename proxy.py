from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
# 允许跨域，前端网页能正常访问接口
CORS(app)

# DeepSeek官方接口地址，固定不用改
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    api_key = data.get("api_key", "")
    params = data.get("params", {})

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    try:
        res = requests.post(DEEPSEEK_API_URL, json=params, headers=headers, timeout=90)
        return jsonify(res.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # 关键改动：自动适配云端端口/本地5001端口
    port = int(os.environ.get("PORT", 5001))
    # 0.0.0.0 允许外网访问，本地原本127.0.0.1仅本机可用
    app.run(host="0.0.0.0", port=port, debug=False)