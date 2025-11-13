# Flask 07 - Phishing API (실습 완성 코드) - 최종 통합
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask, request, jsonify
import json
import os
import re
import uuid
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCANS_FILE = os.path.join(BASE_DIR, 'scans.json')

RULES = [
    {"id": "SHORT_URL", "keywords": ["bit.ly", "t.co", "tinyurl"], "weight": 15},
    {"id": "URGENT", "keywords": ["긴급", "즉시"], "weight": 12},
    {"id": "SUSPICIOUS_TLD", "keywords": [".top", ".xyz", ".club"], "weight": 20},
    {"id": "ACCOUNT_WARNING", "keywords": ["계정 정지", "계정 차단"], "weight": 18},
    {"id": "CLICK_BAIT", "keywords": ["클릭", "확인하세요"], "weight": 10},
    {"id": "PRIZE", "keywords": ["당첨", "상금"], "weight": 15}
]

def load_json(filepath):
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def calculate_score(data):
    score = 0
    matched = []
    text = data.get('email', '') + ' ' + data.get('body', '')
    if 'links' in data:
        text += ' ' + ' '.join(data['links'])
    
    for rule in RULES:
        keywords = rule.get('keywords', [])
        if any(kw in text for kw in keywords):
            score += rule['weight']
            matched.append({"rule_id": rule['id'], "weight": rule['weight']})
    
    return min(score, 100), matched

def get_risk_level(score):
    if score < 30:
        return "낮음"
    elif score < 70:
        return "주의"
    else:
        return "위험"

@app.route('/')
def home():
    return f"""
    <h1>Flask 07 - PhishCheck API (최종)</h1>
    <p>작성자: 최주언</p>
    <hr>
    <h3>GET 요청:</h3>
    <ul>
        <li><a href="/api/status">서버 상태</a></li>
        <li><a href="/api/rules">규칙 목록</a></li>
        <li><a href="/api/scans">검사 이력</a></li>
        <li>/api/scans/:id - 특정 검사 조회</li>
        <li><a href="/api/stats">통계</a></li>
    </ul>
    <h3>POST 요청 (PowerShell):</h3>
    <pre>
# 1. 이메일 검사 (기본)
$json1 = '{{"email":"admin@bank.top","body":"긴급 계정 정지","links":["http://bit.ly/urgent"]}}'
irm http://localhost:5000/api/scan -Method Post -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($json1))

# 2. 이메일 검사 (정상 메일)
$json2 = '{{"email":"normal@company.com","body":"회의 일정 공유드립니다"}}'
irm http://localhost:5000/api/scan -Method Post -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($json2))

# 3. 이메일 검사 (여러 의심 요소)
$json3 = '{{"email":"prize@winner.xyz","body":"당첨! 즉시 클릭하여 상금을 확인하세요","links":["http://t.co/fake123"]}}'
irm http://localhost:5000/api/scan -Method Post -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($json3))
    </pre>
    """

@app.route('/api/status')
def api_status():
    scans = load_json(SCANS_FILE)
    return jsonify({
        "status": "running",
        "author": "최주언",
        "total_scans": len(scans),
        "rules_count": len(RULES)
    })

@app.route('/api/rules')
def get_rules():
    return jsonify({"success": True, "count": len(RULES), "data": RULES})

@app.route('/api/scan', methods=['POST'])
def scan():
    data = request.json
    
    if not data or 'body' not in data:
        return jsonify({"success": False, "error": "body가 필요합니다"}), 400
    
    # 점수 계산
    score, matched = calculate_score(data)
    risk_level = get_risk_level(score)
    
    # 텍스트 분석 - URL/이메일 추출
    body = data.get('body', '')
    email = data.get('email', '')
    links = data.get('links', [])
    
    # URL 추출 (본문에서)
    url_pattern = r'https?://[^\s]+'
    extracted_urls = re.findall(url_pattern, body)
    all_urls = list(set(extracted_urls + links))  # 중복 제거
    
    # 이메일 추출 (본문에서)
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    extracted_emails = re.findall(email_pattern, body)
    if email:
        extracted_emails.insert(0, email)
    extracted_emails = list(set(extracted_emails))  # 중복 제거
    
    result = {
        "scan_id": str(uuid.uuid4()),
        "timestamp": datetime.now().isoformat(),
        "email": email if email else '알 수 없음',
        "score": score,
        "risk_level": risk_level,
        "matched_rules": matched,
        "extracted": {
            "urls": all_urls,
            "emails": extracted_emails
        }
    }
    
    scans = load_json(SCANS_FILE)
    scans.append(result)
    save_json(SCANS_FILE, scans)
    
    return jsonify({"success": True, "data": result})

@app.route('/api/scans')
def get_scans():
    scans = load_json(SCANS_FILE)
    return jsonify({"success": True, "count": len(scans), "data": scans})

@app.route('/api/scans/<scan_id>')
def get_scan(scan_id):
    """특정 검사 결과 조회"""
    scans = load_json(SCANS_FILE)
    scan = next((s for s in scans if s['scan_id'] == scan_id), None)
    
    if scan:
        return jsonify({"success": True, "data": scan})
    else:
        return jsonify({"success": False, "error": "검사 결과를 찾을 수 없습니다"}), 404

@app.route('/api/scans/<scan_id>', methods=['DELETE'])
def delete_scan(scan_id):
    scans = load_json(SCANS_FILE)
    scan = next((s for s in scans if s['scan_id'] == scan_id), None)
    
    if not scan:
        return jsonify({"success": False, "error": "검사 결과를 찾을 수 없습니다"}), 404
    
    scans = [s for s in scans if s['scan_id'] != scan_id]
    save_json(SCANS_FILE, scans)
    
    return jsonify({"success": True, "message": "검사 이력이 삭제되었습니다"})

@app.route('/api/stats')
def get_stats():
    scans = load_json(SCANS_FILE)
    
    if not scans:
        return jsonify({"success": True, "message": "검사 이력이 없습니다", "data": {"total": 0}})
    
    high_risk = sum(1 for s in scans if s.get('risk_level') == '위험')
    medium_risk = sum(1 for s in scans if s.get('risk_level') == '주의')
    low_risk = sum(1 for s in scans if s.get('risk_level') == '낮음')
    
    return jsonify({
        "success": True,
        "data": {
            "total": len(scans),
            "high_risk": high_risk,
            "medium_risk": medium_risk,
            "low_risk": low_risk
        }
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "요청한 리소스를 찾을 수 없습니다"}), 404

if __name__ == '__main__':
    print("🚀 PhishCheck API 서버 시작 - http://localhost:5000")
    print(f"📁 데이터 파일: {SCANS_FILE}")
    print(f"⚙️  등록된 규칙: {len(RULES)}개")
    app.run(debug=True, port=5000)
