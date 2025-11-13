# Flask 02 - Request Handling (실습 완성 코드)
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Flask 02 - Request Handling</h1>
    <p>작성자: 최주언</p>
    <hr>
    <h3>GET 요청:</h3>
    <ul>
        <li><a href="/greet?name=최주언">인사하기</a></li>
        <li><a href="/search?keyword=피싱&count=5">"keyword: 피싱, count: 5개"로 검색하기</a></li>
    </ul>
    <h3>POST 요청 (PowerShell):</h3>
    <pre>irm http://localhost:5000/analyze -Method Post -ContentType "application/json" -Body '{"text":"긴급 조치가 필요합니다"}'</pre>
    """

@app.route('/greet')
def greet():
    name = request.args.get('name', '손님')
    return f"안녕하세요, {name}님!"

@app.route('/search')
def search():
    keyword = request.args.get('keyword', '')
    count = request.args.get('count', '5')
    
    if not keyword:
        return "검색어를 입력해주세요", 400
    
    return f"검색어: {keyword}, 개수: {count}개"

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    
    if not data:
        return "JSON 데이터를 보내주세요", 400
    
    text = data.get('text', '')
    length = len(text)
    has_urgent = '긴급' in text
    has_click = '클릭' in text
    
    return f"길이: {length}자 | 긴급: {has_urgent} | 클릭: {has_click}"

@app.errorhandler(404)
def not_found(error):
    return "404 - 페이지를 찾을 수 없습니다", 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작 - http://localhost:5000")
    app.run(debug=True, port=5000)
