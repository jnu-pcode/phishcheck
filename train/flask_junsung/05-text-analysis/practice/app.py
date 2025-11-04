# Flask 05 - Text Analysis (실습 코드)
# 텍스트에서 키워드와 URL을 찾아보세요!

from flask import Flask, request, jsonify
import ___  # TODO: re 모듈 import

app = Flask(__name__)

# 의심 키워드 목록
SUSPICIOUS_KEYWORDS = ["긴급", "즉시", "계정 정지", "클릭", "당첨"]

@app.route('/')
def home():
    return "<h1>Text Analysis 실습</h1>"

# TODO: POST /api/keywords 라우트 만들기
# 텍스트에서 의심 키워드를 찾아서 반환
___
def find_keywords():
    data = ___.___  # TODO: request.json
    text = data.get('text', '')

    # TODO: SUSPICIOUS_KEYWORDS 중에서 text에 포함된 키워드 찾기
    # 힌트: [kw for kw in SUSPICIOUS_KEYWORDS if kw in text]
    found = ___

    return jsonify({
        "found_keywords": ___,
        "count": len(___)
    })

# TODO: POST /api/extract-urls 라우트 만들기
# 정규표현식으로 URL을 추출
___
def extract_urls():
    data = request.json
    text = data.get('text', '')

    # TODO: 정규표현식으로 URL 찾기
    # 패턴: r'https?://[^\s]+'
    # 힌트: re.findall(패턴, 텍스트)
    url_pattern = ___
    urls = ___.___(___, ___)

    # TODO: 단축 URL 체크
    # bit.ly 또는 t.co가 포함되어 있는지 확인
    short_url_domains = ['bit.ly', 't.co']
    has_short_url = any(___ in url for url in urls for ___ in short_url_domains)

    return jsonify({
        "urls": ___,
        "count": ___,
        "has_short_url": ___
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
