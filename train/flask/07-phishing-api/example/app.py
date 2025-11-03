# Flask 07 - Phishing API (완성 코드)
# 피싱 탐지 API - 전체 통합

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

# ============================================
# 유틸리티 함수들
# ============================================

def load_json(filepath, default=None):
    """JSON 파일 읽기"""
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return default if default is not None else []

def save_json(filepath, data):
    """JSON 파일 쓰기"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ============================================
# 텍스트 분석 함수
# ============================================

def extract_urls(text):
    """URL 추출"""
    url_pattern = r'https?://[^\s]+'
    return re.findall(url_pattern, text)

def extract_emails(text):
    """이메일 추출"""
    email_pattern = r'[\w\.-]+@[\w\.-]+'
    return re.findall(email_pattern, text)

# ============================================
# 규칙 엔진
# ============================================

def check_rule(rule, data):
    """규칙 체크"""
    rule_type = rule.get('type')
    text = ' '.join([
        data.get('email', ''),
        data.get('body', ''),
        ' '.join(data.get('links', []))
    ])

    if rule_type == 'url':
        pattern = rule.get('pattern', '')
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return True, match.group()

    elif rule_type == 'domain':
        pattern = rule.get('pattern', '')
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return True, match.group()

    elif rule_type == 'keyword':
        keywords = rule.get('keywords', [])
        found = [kw for kw in keywords if kw in text]
        if found:
            return True, ', '.join(found)

    return False, None

def calculate_score(data):
    """규칙 기반 점수 계산"""
    rules = load_json(RULES_FILE, [])
    score = 0
    matched = []

    for rule in rules:
        is_match, evidence = check_rule(rule, data)
        if is_match:
            score += rule['weight']
            matched.append({
                "rule_id": rule['rule_id'],
                "message": rule['message'],
                "evidence": evidence,
                "weight": rule['weight']
            })

    return min(score, 100), matched

def get_risk_level(score):
    """위험도 등급"""
    if score < 30:
        return "낮음"
    elif score < 70:
        return "주의"
    else:
        return "위험"

# ============================================
# API 라우트
# ============================================

@app.route('/')
def home():
    return """
    <h1>🛡️ PhishCheck API</h1>
    <h2>피싱 메일 탐지 시스템</h2>
    <h3>API 엔드포인트:</h3>
    <ul>
        <li><strong>POST /api/scan</strong> - 이메일 검사</li>
        <li><strong>GET /api/scans</strong> - 검사 이력</li>
        <li><strong>GET /api/scans/&lt;id&gt;</strong> - 특정 검사 결과</li>
        <li><strong>GET /api/stats</strong> - 통계 정보</li>
        <li><strong>GET /api/rules</strong> - 규칙 목록</li>
    </ul>
    <p>Postman으로 테스트하세요!</p>
    """

@app.route('/api/scan', methods=['POST'])
def scan_email():
    """
    메인 API: 이메일 피싱 검사
    """
    data = request.json

    if not data:
        return jsonify({"error": "데이터가 필요합니다"}), 400

    # 필수 필드 체크
    if 'body' not in data:
        return jsonify({"error": "body 필드가 필요합니다"}), 400

    # 검사 ID 생성
    scan_id = str(uuid.uuid4())

    # 데이터 정리
    email_data = {
        "email": data.get('email', ''),
        "body": data.get('body', ''),
        "links": data.get('links', [])
    }

    # 텍스트 분석
    all_text = email_data['body'] + ' ' + email_data['email']
    extracted_urls = extract_urls(all_text)
    extracted_emails = extract_emails(all_text)

    # links 배열에 추가
    if email_data['links']:
        extracted_urls.extend(email_data['links'])
    extracted_urls = list(set(extracted_urls))  # 중복 제거

    # 점수 계산
    score, matched_rules = calculate_score(email_data)
    risk_level = get_risk_level(score)

    # 결과 객체
    result = {
        "scan_id": scan_id,
        "timestamp": datetime.now().isoformat(),
        "input": email_data,
        "score": score,
        "risk_level": risk_level,
        "matched_rules": matched_rules,
        "rule_count": len(matched_rules),
        "extracted": {
            "urls": extracted_urls,
            "emails": extracted_emails
        }
    }

    # 결과 저장
    scans = load_json(SCANS_FILE, [])
    scans.append(result)
    save_json(SCANS_FILE, scans)

    return jsonify({
        "success": True,
        "data": result
    }), 200

@app.route('/api/scans', methods=['GET'])
def get_scans():
    """검사 이력 조회"""
    scans = load_json(SCANS_FILE, [])

    # 최신순 정렬
    scans.sort(key=lambda x: x.get('timestamp', ''), reverse=True)

    # 페이지네이션 (옵션)
    limit = request.args.get('limit', 10, type=int)
    scans = scans[:limit]

    return jsonify({
        "success": True,
        "count": len(scans),
        "data": scans
    })

@app.route('/api/scans/<scan_id>', methods=['GET'])
def get_scan(scan_id):
    """특정 검사 결과 조회"""
    scans = load_json(SCANS_FILE, [])
    scan = next((s for s in scans if s['scan_id'] == scan_id), None)

    if not scan:
        return jsonify({"error": "검사 결과를 찾을 수 없습니다"}), 404

    return jsonify({
        "success": True,
        "data": scan
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """통계 정보"""
    scans = load_json(SCANS_FILE, [])

    # 위험도별 카운트
    risk_counts = {"낮음": 0, "주의": 0, "위험": 0}
    for scan in scans:
        level = scan.get('risk_level', '낮음')
        risk_counts[level] = risk_counts.get(level, 0) + 1

    # 평균 점수
    if scans:
        avg_score = sum(s.get('score', 0) for s in scans) / len(scans)
    else:
        avg_score = 0

    return jsonify({
        "success": True,
        "data": {
            "total_scans": len(scans),
            "risk_distribution": risk_counts,
            "average_score": round(avg_score, 2)
        }
    })

@app.route('/api/rules', methods=['GET'])
def get_rules():
    """규칙 목록 조회"""
    rules = load_json(RULES_FILE, [])

    return jsonify({
        "success": True,
        "count": len(rules),
        "data": rules
    })

# 에러 핸들러
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "엔드포인트를 찾을 수 없습니다"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "서버 내부 오류"}), 500

if __name__ == '__main__':
    print("🚀 PhishCheck API 서버 시작!")
    print("=" * 70)
    print(f"📁 규칙 파일: {RULES_FILE}")
    print(f"📁 검사 이력: {SCANS_FILE}")
    print()
    print("📍 API 테스트 (Postman):")
    print()
    print("1️⃣  피싱 검사:")
    print("   POST http://localhost:5000/api/scan")
    print('   Body: {')
    print('     "email": "phish@bad.top",')
    print('     "body": "긴급! 계정 정지. 클릭하세요.",')
    print('     "links": ["http://bit.ly/suspicious"]')
    print('   }')
    print()
    print("2️⃣  검사 이력:")
    print("   GET http://localhost:5000/api/scans")
    print()
    print("3️⃣  통계 정보:")
    print("   GET http://localhost:5000/api/stats")
    print()
    print("4️⃣  규칙 목록:")
    print("   GET http://localhost:5000/api/rules")
    print("=" * 70)

    app.run(debug=True, host='0.0.0.0', port=5000)
