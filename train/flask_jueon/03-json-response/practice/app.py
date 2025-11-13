# Flask 03 - JSON Response (실습 완성 코드)
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Flask 03 - JSON Response</h1>
    <p>작성자: 최주언</p>
    <hr>
    <h3>GET 요청:</h3>
    <ul>
        <li><a href="/api/info">프로젝트 정보</a></li>
        <li><a href="/api/user/1">사용자 조회</a></li>
    </ul>
    <h3>POST 요청 (PowerShell):</h3>
    <pre>irm http://localhost:5000/api/scan -Method Post -ContentType "application/json" -Body '{"url":"http://bit.ly/abc123"}'</pre>
    """

@app.route('/api/info')
def api_info():
    return jsonify({
        "project": "PhishCheck",
        "step": 3,
        "topic": "JSON Response",
        "author": "최주언"
    })

@app.route('/api/user/<int:user_id>')
def get_user(user_id):
    users = {
        1: {"name": "최주언", "email": "jueon@example.com"},
        2: {"name": "홍길동", "email": "hong@example.com"}
    }
    
    user = users.get(user_id)
    
    if user:
        return jsonify({"success": True, "data": user})
    else:
        return jsonify({"success": False, "error": "사용자를 찾을 수 없습니다"}), 404

@app.route('/api/scan', methods=['POST'])
def scan_url():
    data = request.json
    
    if not data or 'url' not in data:
        return jsonify({"success": False, "error": "URL이 필요합니다"}), 400
    
    url = data['url']
    is_suspicious = 'bit.ly' in url or 't.co' in url
    
    return jsonify({
        "success": True,
        "data": {
            "url": url,
            "status": "suspicious" if is_suspicious else "safe"
        }
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "요청한 리소스를 찾을 수 없습니다"}), 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작 - http://localhost:5000")
    app.run(debug=True, port=5000)
