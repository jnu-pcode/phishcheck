# Flask 02 - Request Handling (실습 코드)
# GET/POST 요청을 처리하는 API를 만들어보세요!

from flask import Flask, ___  # TODO: request를 import

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Request Handling 실습</h1>
    <p>테스트: <a href="/greet?name=홍길동">/greet?name=홍길동</a></p>
    <p>POST /analyze 는 Postman으로 테스트하세요</p>
    """

# TODO: GET 요청 - /greet 라우트 만들기
# URL에서 'name' 파라미터를 받아서 "안녕하세요, {name}님!" 반환
# 파라미터가 없으면 "안녕하세요, 손님님!" 반환
___
def greet():
    name = ___.___.___(___,  ___)
    return ___

# TODO: POST 요청 - /analyze 라우트 만들기
# JSON으로 {"text": "메시지 내용"} 을 받아서
# 텍스트 길이와 '긴급' 키워드 포함 여부를 반환
___
def analyze():
    data = ___.___
    text = data.get(___, ___)

    length = len(text)
    has_urgent = '긴급' in text

    return f"길이: {length}자, 긴급 키워드: {has_urgent}"

if __name__ == '__main__':
    app.run(debug=True, port=5000)
