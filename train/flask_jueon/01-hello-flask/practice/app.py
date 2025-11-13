# Flask 01 - Hello Flask (실습 완성 코드)
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask

app = Flask(__name__)

# 홈 페이지
@app.route('/')
def home():
    return """
    <h1>🎉 Hello Flask!</h1>
    <h2>PhishCheck 프로젝트</h2>
    <p>작성자: 최주언</p>
    <p><a href="/about">프로젝트 소개</a></p>
    """

# 프로젝트 소개
@app.route('/about')
def about():
    return """
    <h1>프로젝트 소개</h1>
    <p>PhishCheck - 피싱 메일 탐지 시스템</p>
    <p>작성자: 최주언</p>
    <p>학습 날짜: 2025-11-13</p>
    <p><a href="/">← 홈으로</a></p>
    """

# 동적 라우팅 - 사용자 이름
@app.route('/user/<username>')
def show_user(username):
    return f"사용자: {username}"

# 동적 라우팅 - 게시글 번호 (정수 타입)
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f"게시글 번호: {post_id}"

# 404 에러 처리
@app.errorhandler(404)
def page_not_found(error):
    return "404 - 페이지를 찾을 수 없습니다", 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작 - http://localhost:5000")
    app.run(debug=True, port=5000)
