# Flask 07 - Phishing API (실습 코드)
# 지금까지 배운 내용을 통합하여 피싱 탐지 API를 완성하세요!

from flask import Flask, request, jsonify
import json
import os
import re
import uuid
from datetime import datetime

app = Flask(__name__)

# 파일 경로
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
RULES_FILE = os.path.join(DATA_DIR, 'rules.json')
SCANS_FILE = os.path.join(DATA_DIR, 'scans.json')

# 간단한 규칙 (하드코딩)
RULES = [
    {"id": "SHORT_URL", "keywords": ["bit.ly", "t.co"], "weight": 15},
    {"id": "URGENT", "keywords": ["긴급", "즉시"], "weight": 12},
    {"id": "SUSPICIOUS_TLD", "keywords": [".top", ".xyz"], "weight": 20}
]

# TODO: JSON 파일 읽기/쓰기 함수
def load_json(filepath):
    if os.path.exists(filepath):
        with open(filepath, ___, encoding=___) as f:  # TODO: 'r', 'utf-8'
            return json.___(f)  # TODO: load
    return []

def save_json(filepath, data):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, ___, encoding=___) as f:  # TODO: 'w', 'utf-8'
        json.___(data, f, ensure_ascii=___, indent=___)  # TODO: dump, False, 2

# TODO: 점수 계산 함수
def calculate_score(data):
    """규칙에 따라 점수 계산"""
    score = 0
    matched = []

    # 모든 텍스트 합치기
    text = data.get('email', '') + ' ' + data.get('body', '')
    if 'links' in data:
        text += ' ' + ' '.join(data['links'])

    # TODO: 각 규칙 체크
    for rule in RULES:
        keywords = rule.get('keywords', [])

        # TODO: 키워드가 text에 있는지 체크
        if any(___ in ___ for ___ in ___):
            score += ___  # TODO: 가중치 추가
            matched.append({"rule_id": rule['id'], "weight": rule['weight']})

    return min(___, 100), ___  # TODO: score, matched

# TODO: 위험도 등급
def get_risk_level(score):
    if score < ___:  # TODO: 30
        return ___    # TODO: "낮음"
    elif score < ___:  # TODO: 70
        return ___    # TODO: "주의"
    else:
        return ___    # TODO: "위험"

@app.route('/')
def home():
    return "<h1>PhishCheck API 실습</h1>"

# TODO: POST /api/scan - 이메일 검사 API
___
def scan():
    data = ___.___  # TODO: request.json

    if not data or 'body' not in data:
        return jsonify({"error": "body가 필요합니다"}), 400

    # TODO: 점수 계산
    score, matched = ___(data)

    # TODO: 위험도 등급
    risk_level = ___(score)

    # TODO: 결과 객체 생성
    result = {
        "scan_id": str(uuid.uuid4()),
        "timestamp": datetime.now().isoformat(),
        "score": ___,
        "risk_level": ___,
        "matched_rules": ___
    }

    # TODO: 파일에 저장
    scans = ___(SCANS_FILE)
    scans.___(result)  # TODO: append
    ___(SCANS_FILE, scans)

    return jsonify({"success": True, "data": result})

# TODO: GET /api/scans - 검사 이력 조회
___
def get_scans():
    scans = load_json(___)  # TODO: SCANS_FILE

    return jsonify({
        "success": ___,
        "count": len(___),
        "data": ___
    })

if __name__ == '__main__':
    print("🚀 PhishCheck API 실습 서버 시작!")
    app.run(debug=True, port=5000)
