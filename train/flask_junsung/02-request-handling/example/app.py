# Flask 02 - Request Handling (완성 코드)
# GET/POST 요청을 처리하고 클라이언트 데이터를 받는 방법을 배웁니다.

from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Flask 02 - Request Handling</h1>
    <h2>GET 요청 테스트:</h2>
    <ul>
        <li><a href="/greet?name=홍길동">GET /greet?name=홍길동</a></li>
        <li><a href="/search?keyword=피싱&count=10">GET /search?keyword=피싱&count=10</a></li>
        <li><a href="/calculate?a=10&b=5&op=add">GET /calculate?a=10&b=5&op=add</a></li>
    </ul>
    <h2>POST 요청 테스트:</h2>
    <p>Postman 또는 curl로 테스트하세요:</p>
    <pre>curl -X POST http://localhost:5000/check -H "Content-Type: application/json" -d '{"email":"test@example.com","body":"긴급 조치 필요"}'</pre>
    """

# GET 요청 - 기본
@app.route('/greet')
def greet():
    name = request.args.get('name', '손님')
    return f"안녕하세요, {name}님! 👋"

# GET 요청 - 여러 파라미터
@app.route('/search')
def search():
    keyword = request.args.get('keyword', '')
    count = request.args.get('count', '5')

    if not keyword:
        return "❌ 검색어를 입력해주세요!", 400

    try:
        count = int(count)
    except ValueError:
        return "❌ count는 숫자여야 합니다!", 400

    return f"""
    🔍 검색 결과
    - 검색어: {keyword}
    - 요청 개수: {count}개
    """

# GET 요청 - 계산기 예제 (추가)
@app.route('/calculate')
def calculate():
    """
    GET 요청으로 간단한 계산 수행
    예: /calculate?a=10&b=5&op=add
    """
    try:
        a = float(request.args.get('a', 0))
        b = float(request.args.get('b', 0))
        op = request.args.get('op', 'add')

        operations = {
            'add': a + b,
            'sub': a - b,
            'mul': a * b,
            'div': a / b if b != 0 else '에러: 0으로 나눌 수 없음'
        }

        result = operations.get(op, '지원하지 않는 연산')
        return f"{a} {op} {b} = {result}"

    except Exception as e:
        return f"❌ 에러: {str(e)}", 400

# POST 요청 - JSON 데이터
@app.route('/check', methods=['POST'])
def check_email():
    data = request.json

    if not data:
        return "❌ JSON 데이터를 보내주세요!", 400

    email = data.get('email', '알 수 없음')
    body = data.get('body', '')

    suspicious_keywords = ['긴급', '계정 정지', '즉시', '확인 필요', '클릭']
    found_keywords = [kw for kw in suspicious_keywords if kw in body]
    is_suspicious = len(found_keywords) > 0

    return f"""
    📧 이메일 검사 결과
    - 발신자: {email}
    - 본문 길이: {len(body)}자
    - 의심 여부: {'⚠️ 주의' if is_suspicious else '✅ 정상'}
    - 감지된 키워드: {found_keywords}
    """

# POST 요청 - 사용자 등록 예제 (추가)
@app.route('/register', methods=['POST'])
def register():
    """
    사용자 등록 정보를 받아서 검증
    필수 필드: username, email, password
    """
    data = request.json

    if not data:
        return "❌ 데이터가 없습니다!", 400

    # 필수 필드 체크
    required_fields = ['username', 'email', 'password']
    missing_fields = [field for field in required_fields if field not in data]

    if missing_fields:
        return f"❌ 필수 필드 누락: {missing_fields}", 400

    username = data['username']
    email = data['email']

    # 간단한 검증
    if len(username) < 3:
        return "❌ 사용자명은 3자 이상이어야 합니다!", 400

    if '@' not in email:
        return "❌ 올바른 이메일 형식이 아닙니다!", 400

    return f"✅ 등록 성공! 사용자: {username}, 이메일: {email}"

# GET/POST 둘 다 허용
@app.route('/multi', methods=['GET', 'POST'])
def multi_method():
    if request.method == 'GET':
        return "GET 요청입니다. POST로 데이터를 보내보세요!"
    elif request.method == 'POST':
        data = request.json
        return f"POST 요청입니다. 받은 데이터: {data}"

# 에러 처리
@app.errorhandler(404)
def not_found(error):
    return "❌ 404 - 페이지를 찾을 수 없습니다!", 404

@app.errorhandler(500)
def internal_error(error):
    return "❌ 500 - 서버 내부 오류가 발생했습니다!", 500

if __name__ == '__main__':
    print("🚀 Flask 서버 시작!")
    print("-" * 60)
    print("📍 GET 요청 테스트:")
    print("   http://localhost:5000/greet?name=홍길동")
    print("   http://localhost:5000/search?keyword=피싱&count=10")
    print("   http://localhost:5000/calculate?a=10&b=5&op=add")
    print()
    print("📍 POST 요청 테스트 (Postman 권장):")
    print("   POST http://localhost:5000/check")
    print('   Body: {"email":"test@example.com","body":"긴급 조치"}')
    print()
    print("   POST http://localhost:5000/register")
    print('   Body: {"username":"홍길동","email":"hong@example.com","password":"1234"}')
    print("-" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)
