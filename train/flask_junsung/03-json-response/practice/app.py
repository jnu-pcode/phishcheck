# Flask 03 - JSON Response (실습 코드)
# JSON 형식으로 응답을 보내는 API를 만들어보세요!

from flask import Flask, request, ___  # TODO: jsonify를 import

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>JSON Response 실습</h1>
    <p><a href="/api/info">GET /api/info</a></p>
    <p>POST /api/scan (Postman으로 테스트)</p>
    """

# TODO: /api/info 라우트 만들기
# JSON 형식으로 다음 정보를 반환하세요:
# {"project": "PhishCheck", "step": 3, "topic": "JSON Response"}
___
def api_info():
    return ___({
        "project": ___,
        "step": ___,
        "topic": ___
    })

# TODO: /api/scan 라우트 만들기 (POST)
# JSON으로 {"url": "http://example.com"} 을 받아서
# 단축 URL(bit.ly, t.co)이면 suspicious, 아니면 safe를 반환
# 응답 형식: {"status": "suspicious" 또는 "safe", "url": 받은 URL}
___
def scan_url():
    data = ___.___

    if not data or 'url' not in data:
        return jsonify({"error": "URL이 필요합니다"}), ___  # TODO: 400 상태 코드

    url = data['url']

    # TODO: 단축 URL 체크
    # 'bit.ly' 또는 't.co'가 url에 포함되어 있으면 suspicious
    is_suspicious = ___ in url or ___ in url

    status = "suspicious" if is_suspicious else "safe"

    return ___({
        "status": ___,
        "url": ___
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
