# Flask 01 - Hello Flask (실습 코드)
# 빈칸(___)을 채워서 Flask 서버를 완성하세요!

# TODO: Flask를 import 하세요
from flask import ___

app = ___(_____)

# TODO: 홈 페이지('/') 라우트를 만드세요
# "Hello Flask! PhishCheck에 오신 것을 환영합니다!" 를 반환하세요
___
def home():
    return ___

# TODO: '/about' 라우트를 만드세요
# 본인의 이름과 학습 날짜를 포함한 메시지를 반환하세요
___
def about():
    return ___

if __name__ == '___':
    app.run(debug=___, port=___)
