# Flask 04 - JSON File I/O (실습 완성 코드)
# 작성자: 최주언 | 작성일: 2025-11-13

from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLES_FILE = os.path.join(BASE_DIR, 'samples.json')

def load_samples():
    if os.path.exists(SAMPLES_FILE):
        with open(SAMPLES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_samples(samples):
    with open(SAMPLES_FILE, 'w', encoding='utf-8') as f:
        json.dump(samples, f, ensure_ascii=False, indent=2)

@app.route('/')
def home():
    return """
    <h1>Flask 04 - JSON File I/O</h1>
    <p>작성자: 최주언</p>
    <hr>
    <h3>GET 요청:</h3>
    <ul>
        <li><a href="/api/samples">샘플 목록</a></li>
        <li><a href="/api/samples/1">샘플 조회 (ID: 1)</a></li>
    </ul>
    <h3>POST 요청 (PowerShell):</h3>
    <pre>
$json = '{"email":"test@example.com","body":"긴급","label":"phishing"}'
irm http://localhost:5000/api/samples -Method Post -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($json))
    </pre>
    """

@app.route('/api/samples')
def get_samples():
    samples = load_samples()
    return jsonify({"success": True, "count": len(samples), "data": samples})

@app.route('/api/samples/<int:sample_id>')
def get_sample(sample_id):
    samples = load_samples()
    sample = next((s for s in samples if s['id'] == sample_id), None)
    
    if sample:
        return jsonify({"success": True, "data": sample})
    else:
        return jsonify({"success": False, "error": "샘플을 찾을 수 없습니다"}), 404

@app.route('/api/samples', methods=['POST'])
def create_sample():
    data = request.json
    
    if not data:
        return jsonify({"success": False, "error": "데이터가 필요합니다"}), 400
    
    samples = load_samples()
    new_id = max([s['id'] for s in samples], default=0) + 1
    
    new_sample = {
        "id": new_id,
        "email": data.get('email'),
        "body": data.get('body'),
        "label": data.get('label'),
        "created_at": datetime.now().isoformat()
    }
    
    samples.append(new_sample)
    save_samples(samples)
    
    return jsonify({"success": True, "data": new_sample}), 201

@app.route('/api/samples/<int:sample_id>', methods=['DELETE'])
def delete_sample(sample_id):
    samples = load_samples()
    sample = next((s for s in samples if s['id'] == sample_id), None)
    
    if not sample:
        return jsonify({"success": False, "error": "샘플을 찾을 수 없습니다"}), 404
    
    samples = [s for s in samples if s['id'] != sample_id]
    save_samples(samples)
    
    return jsonify({"success": True, "message": "샘플이 삭제되었습니다"})

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "요청한 리소스를 찾을 수 없습니다"}), 404

if __name__ == '__main__':
    print("🚀 Flask 서버 시작 - http://localhost:5000")
    print(f"📁 JSON 파일: {SAMPLES_FILE}")
    app.run(debug=True, port=5000)
