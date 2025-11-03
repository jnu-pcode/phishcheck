# Flask 06 - Rule Engine (완성 코드)
# 규칙 기반 피싱 탐지 엔진 구현

from flask import Flask, request, jsonify
import json
import os
import re

app = Flask(__name__)

# 파일 경로
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
RULES_FILE = os.path.join(DATA_DIR, 'rules.json')

# 규칙 로드
def load_rules():
    """rules.json 파일에서 규칙 로드"""
    if os.path.exists(RULES_FILE):
        with open(RULES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# 규칙 체크 함수
def check_rule(rule, data):
    """
    규칙을 데이터에 적용하여 매칭 여부 확인
    매칭되면 (True, evidence) 반환
    """
    rule_type = rule.get('type')

    if rule_type == 'url':
        # URL 패턴 체크
        url = data.get('url', '')
        pattern = rule.get('pattern', '')
        match = re.search(pattern, url, re.IGNORECASE)
        if match:
            return True, match.group()
        return False, None

    elif rule_type == 'domain':
        # 도메인 패턴 체크 (email, url 모두 검사)
        email = data.get('email', '')
        url = data.get('url', '')
        pattern = rule.get('pattern', '')

        match = re.search(pattern, email, re.IGNORECASE)
        if match:
            return True, email

        match = re.search(pattern, url, re.IGNORECASE)
        if match:
            return True, url

        return False, None

    elif rule_type == 'keyword':
        # 키워드 체크 (본문에서 검색)
        body = data.get('body', '')
        keywords = rule.get('keywords', [])

        found = [kw for kw in keywords if kw in body]
        if found:
            return True, ', '.join(found)
        return False, None

    elif rule_type == 'pattern':
        # 일반 패턴 체크 (모든 필드)
        text = ' '.join([
            data.get('email', ''),
            data.get('body', ''),
            data.get('url', '')
        ])
        pattern = rule.get('pattern', '')
        if pattern in text:
            return True, pattern
        return False, None

    return False, None

# 점수 계산
def calculate_score(data, rules):
    """
    규칙을 순회하며 점수 계산
    """
    total_score = 0
    matched_rules = []

    for rule in rules:
        if not rule.get('enabled', True):
            continue

        is_match, evidence = check_rule(rule, data)

        if is_match:
            total_score += rule['weight']
            matched_rules.append({
                "rule_id": rule['rule_id'],
                "message": rule['message'],
                "evidence": evidence,
                "weight": rule['weight']
            })

    # 최대 100점
    total_score = min(total_score, 100)

    return total_score, matched_rules

# 위험도 등급
def get_risk_level(score):
    """점수를 등급으로 변환"""
    if score < 30:
        return "낮음"
    elif score < 70:
        return "주의"
    else:
        return "위험"

@app.route('/')
def home():
    return """
    <h1>Flask 06 - Rule Engine</h1>
    <h2>API 엔드포인트:</h2>
    <ul>
        <li>POST /api/scan - 피싱 검사 (규칙 엔진)</li>
        <li>GET /api/rules - 규칙 목록 조회</li>
        <li>POST /api/test-rule - 특정 규칙 테스트</li>
    </ul>
    """

# 메인 API: 피싱 검사
@app.route('/api/scan', methods=['POST'])
def scan_email():
    """
    이메일 데이터를 받아서 규칙 엔진으로 분석
    """
    data = request.json

    if not data:
        return jsonify({"error": "데이터가 필요합니다"}), 400

    # 필수 필드 기본값 설정
    email_data = {
        "email": data.get('email', ''),
        "body": data.get('body', ''),
        "url": data.get('url', '')
    }

    # 규칙 로드
    rules = load_rules()

    # 점수 계산
    score, matched_rules = calculate_score(email_data, rules)

    # 위험도 등급
    risk_level = get_risk_level(score)

    return jsonify({
        "success": True,
        "data": {
            "score": score,
            "risk_level": risk_level,
            "matched_rules": matched_rules,
            "rule_count": len(matched_rules),
            "input": email_data
        }
    })

# 규칙 목록 조회
@app.route('/api/rules', methods=['GET'])
def get_rules():
    """등록된 모든 규칙 조회"""
    rules = load_rules()

    # 통계 정보
    enabled_count = sum(1 for r in rules if r.get('enabled', True))

    return jsonify({
        "success": True,
        "data": {
            "rules": rules,
            "total_count": len(rules),
            "enabled_count": enabled_count
        }
    })

# 특정 규칙 테스트
@app.route('/api/test-rule', methods=['POST'])
def test_rule():
    """
    특정 규칙만 테스트
    """
    data = request.json

    rule_id = data.get('rule_id')
    test_data = data.get('data', {})

    if not rule_id:
        return jsonify({"error": "rule_id가 필요합니다"}), 400

    # 규칙 찾기
    rules = load_rules()
    rule = next((r for r in rules if r['rule_id'] == rule_id), None)

    if not rule:
        return jsonify({"error": "규칙을 찾을 수 없습니다"}), 404

    # 규칙 적용
    is_match, evidence = check_rule(rule, test_data)

    return jsonify({
        "success": True,
        "data": {
            "rule_id": rule_id,
            "is_match": is_match,
            "evidence": evidence,
            "weight": rule['weight'] if is_match else 0,
            "rule": rule
        }
    })

# 배치 스캔
@app.route('/api/batch-scan', methods=['POST'])
def batch_scan():
    """
    여러 이메일을 한번에 검사
    """
    data = request.json
    emails = data.get('emails', [])

    if not emails:
        return jsonify({"error": "emails 배열이 필요합니다"}), 400

    rules = load_rules()
    results = []

    for email_data in emails:
        score, matched_rules = calculate_score(email_data, rules)
        risk_level = get_risk_level(score)

        results.append({
            "email": email_data.get('email', ''),
            "score": score,
            "risk_level": risk_level,
            "matched_rule_count": len(matched_rules)
        })

    # 통계
    high_risk_count = sum(1 for r in results if r['risk_level'] == "위험")
    medium_risk_count = sum(1 for r in results if r['risk_level'] == "주의")
    low_risk_count = sum(1 for r in results if r['risk_level'] == "낮음")

    return jsonify({
        "success": True,
        "data": {
            "results": results,
            "total": len(results),
            "stats": {
                "high_risk": high_risk_count,
                "medium_risk": medium_risk_count,
                "low_risk": low_risk_count
            }
        }
    })

if __name__ == '__main__':
    print("🚀 Flask 서버 시작!")
    print("-" * 60)
    print(f"📁 규칙 파일: {RULES_FILE}")
    print()
    print("📍 테스트 (Postman):")
    print("   POST http://localhost:5000/api/scan")
    print('   Body: {')
    print('     "email": "phish@bad.top",')
    print('     "body": "긴급! 계정이 정지됩니다. 클릭하세요.",')
    print('     "url": "http://bit.ly/suspicious"')
    print('   }')
    print()
    print("   GET http://localhost:5000/api/rules")
    print("-" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)
