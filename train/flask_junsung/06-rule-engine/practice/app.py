# Flask 06 - Rule Engine (실습 코드)
# 규칙 기반 점수 계산 시스템을 만들어보세요!

from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# 간단한 규칙 정의 (딕셔너리 리스트)
RULES = [
    {
        "id": "SHORT_URL",
        "weight": 15,
        "message": "단축 URL 사용",
        "keywords": ["bit.ly", "t.co"]
    },
    {
        "id": "URGENT",
        "weight": 12,
        "message": "긴급 키워드",
        "keywords": ["긴급", "즉시"]
    },
    {
        "id": "SUSPICIOUS_TLD",
        "weight": 20,
        "message": "의심 도메인",
        "keywords": [".top", ".xyz"]
    }
]

@app.route('/')
def home():
    return "<h1>Rule Engine 실습</h1>"

# TODO: 점수 계산 함수 만들기
def calculate_score(data):
    """
    데이터를 받아서 규칙에 따라 점수 계산
    """
    score = 0
    matched = []

    # 모든 텍스트를 합침
    text = data.get('email', '') + ' ' + data.get('body', '') + ' ' + data.get('url', '')

    # TODO: 각 규칙을 순회하며 체크
    for rule in RULES:
        keywords = rule.get('keywords', [])

        # TODO: 키워드 중 하나라도 text에 포함되어 있으면
        # 힌트: any(kw in text for kw in keywords)
        if any(___ in ___ for ___ in ___):
            score += ___['weight']  # TODO: 가중치 추가
            matched.append({
                "rule_id": ___['id'],
                "message": ___['message'],
                "weight": ___['weight']
            })

    return ___, ___  # TODO: score, matched 반환

# TODO: 위험도 등급 함수 만들기
def get_risk_level(score):
    """점수를 등급으로 변환"""
    # TODO: 30점 미만 → "낮음"
    # TODO: 70점 미만 → "주의"
    # TODO: 70점 이상 → "위험"
    if score < ___:
        return ___
    elif score < ___:
        return ___
    else:
        return ___

# TODO: POST /api/check 라우트 만들기
# email, body, url을 받아서 점수 계산 후 반환
___
def check():
    data = ___.___

    # TODO: calculate_score 함수 호출
    score, matched = ___(data)

    # TODO: get_risk_level 함수 호출
    risk_level = ___(score)

    return jsonify({
        "score": ___,
        "risk_level": ___,
        "matched_rules": ___,
        "rule_count": len(___)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
