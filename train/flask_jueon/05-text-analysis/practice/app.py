# Flask 05 - Text Analysis (실습 완성 코드)
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask, request, jsonify
import re

app = Flask(__name__)

SUSPICIOUS_KEYWORDS = ["긴급", "즉시", "계정 정지", "클릭", "당첨"]

@app.route('/')
def home():
    return """
    <h1>Flask 05 - Text Analysis</h1>
    <p>작성자: 최주언</p>
    <hr>
    <h3>POST 요청 (PowerShell):</h3>
    <pre>
# 키워드 찾기
irm http://localhost:5000/api/keywords -Method Post -ContentType "application/json" -Body '{"text":"긴급 조치가 필요합니다"}'

# URL 추출
irm http://localhost:5000/api/extract-urls -Method Post -ContentType "application/json" -Body '{"text":"http://bit.ly/abc https://google.com"}'

# 이메일 추출
irm http://localhost:5000/api/extract-emails -Method Post -ContentType "application/json" -Body '{"text":"연락처: test@example.com, admin@company.com"}'
    </pre>
    """

@app.route('/api/keywords', methods=['POST'])
def find_keywords():
    data = request.json
    
    if not data or 'text' not in data:
        return jsonify({"success": False, "error": "text 필드가 필요합니다"}), 400
    
    text = data.get('text', '')
    found = [kw for kw in SUSPICIOUS_KEYWORDS if kw in text]
    
    return jsonify({
        "success": True,
        "data": {
            "found_keywords": found,
            "count": len(found)
        }
    })

@app.route('/api/extract-urls', methods=['POST'])
def extract_urls():
    data = request.json
    
    if not data or 'text' not in data:
        return jsonify({"success": False, "error": "text 필드가 필요합니다"}), 400
    
    text = data.get('text', '')
    url_pattern = r'https?://[^\s]+'
    urls = re.findall(url_pattern, text)
    
    short_url_domains = ['bit.ly', 't.co', 'tinyurl']
    has_short_url = any(domain in url for url in urls for domain in short_url_domains)
    
    return jsonify({
        "success": True,
        "data": {
            "urls": urls,
            "count": len(urls),
            "has_short_url": has_short_url
        }
    })

@app.route('/api/extract-emails', methods=['POST'])
def extract_emails():
    data = request.json
    
    if not data or 'text' not in data:
        return jsonify({"success": False, "error": "text 필드가 필요합니다"}), 400
    
    text = data.get('text', '')
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, text)
    
    return jsonify({
        "success": True,
        "data": {
            "emails": emails,
            "count": len(emails)
        }
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "요청한 리소스를 찾을 수 없습니다"}), 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작 - http://localhost:5000")
    app.run(debug=True, port=5000)
