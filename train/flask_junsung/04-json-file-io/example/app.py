# Flask 04 - JSON File I/O (완성 코드)
# JSON 파일을 읽고 쓰는 방법을 배웁니다.

from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# 파일 경로 설정 (절대 경로 사용)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
SAMPLES_FILE = os.path.join(DATA_DIR, 'samples.json')

# 유틸리티 함수: JSON 파일 읽기
def load_samples():
    """
    samples.json 파일을 읽어서 Python 리스트로 반환
    파일이 없으면 빈 리스트 반환
    """
    if os.path.exists(SAMPLES_FILE):
        with open(SAMPLES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# 유틸리티 함수: JSON 파일 쓰기
def save_samples(samples):
    """
    Python 리스트를 samples.json 파일에 저장
    """
    # data 디렉토리가 없으면 생성
    os.makedirs(DATA_DIR, exist_ok=True)

    with open(SAMPLES_FILE, 'w', encoding='utf-8') as f:
        json.dump(samples, f, ensure_ascii=False, indent=2)

@app.route('/')
def home():
    return """
    <h1>Flask 04 - JSON File I/O</h1>
    <h2>API 엔드포인트:</h2>
    <ul>
        <li>GET /api/samples - 전체 샘플 목록</li>
        <li>GET /api/samples/&lt;id&gt; - 특정 샘플 조회</li>
        <li>POST /api/samples - 새 샘플 추가</li>
        <li>DELETE /api/samples/&lt;id&gt; - 샘플 삭제</li>
        <li>GET /api/stats - 통계 정보</li>
    </ul>
    <p>Postman으로 테스트하세요!</p>
    """

# READ - 전체 샘플 목록 조회
@app.route('/api/samples', methods=['GET'])
def get_samples():
    """
    모든 샘플 데이터를 JSON 파일에서 읽어서 반환
    """
    samples = load_samples()

    return jsonify({
        "success": True,
        "count": len(samples),
        "data": samples
    })

# READ - 특정 샘플 조회
@app.route('/api/samples/<int:sample_id>', methods=['GET'])
def get_sample(sample_id):
    """
    ID로 특정 샘플 하나만 조회
    """
    samples = load_samples()

    # ID가 일치하는 샘플 찾기
    sample = next((s for s in samples if s['id'] == sample_id), None)

    if sample:
        return jsonify({
            "success": True,
            "data": sample
        })
    else:
        return jsonify({
            "success": False,
            "error": "샘플을 찾을 수 없습니다"
        }), 404

# CREATE - 새 샘플 추가
@app.route('/api/samples', methods=['POST'])
def create_sample():
    """
    새로운 샘플을 JSON 파일에 추가
    """
    data = request.json

    # 필수 필드 검증
    required_fields = ['email', 'body', 'label']
    for field in required_fields:
        if field not in data:
            return jsonify({
                "success": False,
                "error": f"'{field}' 필드가 필요합니다"
            }), 400

    samples = load_samples()

    # 새 ID 생성 (현재 최대 ID + 1)
    new_id = max([s['id'] for s in samples], default=0) + 1

    # 새 샘플 생성
    new_sample = {
        "id": new_id,
        "email": data['email'],
        "body": data['body'],
        "label": data['label'],
        "created_at": data.get('created_at', '2024-11-03')
    }

    # 리스트에 추가
    samples.append(new_sample)

    # 파일에 저장
    save_samples(samples)

    return jsonify({
        "success": True,
        "message": "샘플이 추가되었습니다",
        "data": new_sample
    }), 201

# DELETE - 샘플 삭제
@app.route('/api/samples/<int:sample_id>', methods=['DELETE'])
def delete_sample(sample_id):
    """
    ID로 샘플을 찾아서 삭제
    """
    samples = load_samples()

    # 삭제할 샘플 찾기
    sample_to_delete = next((s for s in samples if s['id'] == sample_id), None)

    if not sample_to_delete:
        return jsonify({
            "success": False,
            "error": "샘플을 찾을 수 없습니다"
        }), 404

    # 리스트에서 제거
    samples.remove(sample_to_delete)

    # 파일에 저장
    save_samples(samples)

    return jsonify({
        "success": True,
        "message": "샘플이 삭제되었습니다",
        "deleted": sample_to_delete
    })

# 통계 정보
@app.route('/api/stats')
def get_stats():
    """
    샘플 통계 정보 제공
    """
    samples = load_samples()

    phishing_count = sum(1 for s in samples if s['label'] == 'phishing')
    normal_count = sum(1 for s in samples if s['label'] == 'normal')

    return jsonify({
        "success": True,
        "data": {
            "total": len(samples),
            "phishing": phishing_count,
            "normal": normal_count
        }
    })

# 파일 초기화 (개발용)
@app.route('/api/reset', methods=['POST'])
def reset_data():
    """
    샘플 데이터를 초기 상태로 리셋
    """
    initial_data = [
        {
            "id": 1,
            "email": "phishing@suspicious.com",
            "body": "긴급! 귀하의 계정이 정지됩니다.",
            "label": "phishing",
            "created_at": "2024-11-01"
        },
        {
            "id": 2,
            "email": "normal@company.com",
            "body": "회의 일정을 공유드립니다.",
            "label": "normal",
            "created_at": "2024-11-02"
        }
    ]

    save_samples(initial_data)

    return jsonify({
        "success": True,
        "message": "데이터가 초기화되었습니다"
    })

if __name__ == '__main__':
    print("🚀 Flask 서버 시작!")
    print("-" * 60)
    print(f"📁 데이터 파일: {SAMPLES_FILE}")
    print()
    print("📍 API 테스트 (Postman):")
    print("   GET    http://localhost:5000/api/samples")
    print("   GET    http://localhost:5000/api/samples/1")
    print("   POST   http://localhost:5000/api/samples")
    print("   DELETE http://localhost:5000/api/samples/1")
    print("   GET    http://localhost:5000/api/stats")
    print("-" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)
