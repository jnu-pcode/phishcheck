# Flask 06 - Rule Engine (실습 완성 코드)
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask, request, jsonify
import json
import os
import re

app = Flask(__name__)

# 파일 경로
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RULES_FILE = os.path.join(BASE_DIR, 'rules.json')

# 규칙 로드
def load_rules():
    if os.path.exists(RULES_FILE):
        with open(RULES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# 점수 계산
def calculate_score(data):
    rules = load_rules()
    score = 0
    matched = []
    
    # 모든 텍스트 합치기
    text = data.get('email', '') + ' ' + data.get('body', '') + ' ' + data.get('url', '')
    
    # 각 규칙 체크
    for rule in rules:
        if not rule.get('enabled', True):
            continue
            
        rule_type = rule.get('type')
        
        # keyword 타입
        if rule_type == 'keyword':
            keywords = rule.get('keywords', [])
            found = [kw for kw in keywords if kw in text]
            if found:
                score += rule['weight']
                matched.append({
                    "rule_id": rule['rule_id'],
                    "message": rule['message'],
                    "evidence": ', '.join(found),
                    "weight": rule['weight']
                })
        
        # domain 타입 (정규표현식)
        elif rule_type == 'domain':
            pattern = rule.get('pattern', '')
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                score += rule['weight']
                matched.append({
                    "rule_id": rule['rule_id'],
                    "message": rule['message'],
                    "evidence": match.group(),
                    "weight": rule['weight']
                })
    
    return min(score, 100), matched

# 위험도 등급
def get_risk_level(score):
    if score < 30:
        return "낮음"
    elif score < 70:
        return "주의"
    else:
        return "위험"

@app.route('/')
def home():
    rules = load_rules()
    return f"""
    <h1>Flask 06 - Rule Engine</h1>
    <p>작성자: 최주언</p>
    <p>등록된 규칙: {len(rules)}개</p>
    <hr>
    <h3>GET 요청:</h3>
    <ul>
        <li><a href="/api/rules">규칙 목록</a></li>
    </ul>
    <h3>POST 요청 (PowerShell):</h3>
    <pre>
$json = '{{"email":"test@example.top","body":"긴급 조치","url":"http://bit.ly/abc"}}'
irm http://localhost:5000/api/check -Method Post -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($json))
    </pre>
    """

@app.route('/api/rules')
def get_rules():
    rules = load_rules()
    return jsonify({"success": True, "count": len(rules), "data": rules})

@app.route('/api/check', methods=['POST'])
def check():
    data = request.json
    
    if not data:
        return jsonify({"success": False, "error": "데이터가 필요합니다"}), 400
    
    score, matched = calculate_score(data)
    risk_level = get_risk_level(score)
    
    return jsonify({
        "success": True,
        "data": {
            "score": score,
            "risk_level": risk_level,
            "matched_rules": matched,
            "rule_count": len(matched)
        }
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "요청한 리소스를 찾을 수 없습니다"}), 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작 - http://localhost:5000")
    print(f"📁 규칙 파일: {RULES_FILE}")
    app.run(debug=True, port=5000)
