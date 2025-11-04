# Flask 01 - Hello Flask (완성 코드)
# Flask의 기본 구조와 라우팅을 배웁니다.

from flask import Flask

app = Flask(__name__)

# 기본 라우팅
@app.route('/')
def home():
    return "Hello Flask! 🎉 PhishCheck 프로젝트에 오신 것을 환영합니다!"

@app.route('/info')
def info():
    return """
    <h1>PhishCheck 프로젝트</h1>
    <p>이메일 피싱 탐지 웹 애플리케이션</p>
    <ul>
        <li>Frontend: React</li>
        <li>Backend: Flask</li>
        <li>학습 단계: 01 - Hello Flask</li>
    </ul>
    <p><a href="/">홈으로</a></p>
    """

@app.route('/test')
def test():
    return "테스트 페이지입니다. 라우팅이 잘 작동하고 있습니다! ✅"

# 추가 예제: 동적 라우팅 (URL에 변수 포함)
@app.route('/user/<username>')
def show_user(username):
    """
    URL에 변수를 포함시킬 수 있습니다.
    예: /user/alice → "사용자: alice"
    """
    return f"사용자: {username}"

@app.route('/post/<int:post_id>')
def show_post(post_id):
    """
    타입을 지정할 수도 있습니다 (int, float, path 등)
    예: /post/123 → "게시글 번호: 123"
    """
    return f"게시글 번호: {post_id}"

# 추가 예제: 여러 경로를 하나의 함수로
@app.route('/about')
@app.route('/contact')
def about():
    """
    여러 URL을 같은 함수에 연결할 수 있습니다.
    /about 와 /contact 모두 이 함수를 실행합니다.
    """
    return "문의: phishcheck@example.com"

# 에러 처리
@app.errorhandler(404)
def page_not_found(error):
    """
    404 에러 (페이지 없음) 발생 시 실행됩니다.
    """
    return """
    <h1>404 - 페이지를 찾을 수 없습니다</h1>
    <p><a href="/">홈으로 돌아가기</a></p>
    """, 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작!")
    print("📍 다음 주소로 테스트하세요:")
    print("   http://localhost:5000/")
    print("   http://localhost:5000/info")
    print("   http://localhost:5000/user/홍길동")
    print("   http://localhost:5000/post/42")
    print("⏹️  종료: Ctrl+C")
    print("-" * 50)

    app.run(debug=True, host='0.0.0.0', port=5000)
