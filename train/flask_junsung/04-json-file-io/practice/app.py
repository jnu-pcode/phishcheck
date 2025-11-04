# Flask 04 - JSON File I/O (실습 코드)
# JSON 파일을 읽고 쓰는 API를 만들어보세요!

from flask import Flask, request, jsonify
import ___  # TODO: json 모듈 import
import os

app = Flask(__name__)

# 파일 경로 설정
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
SAMPLES_FILE = os.path.join(DATA_DIR, 'samples.json')

# TODO: JSON 파일 읽기 함수 완성
def load_samples():
    """samples.json 파일을 읽어서 리스트 반환"""
    if os.path.exists(SAMPLES_FILE):
        with open(SAMPLES_FILE, ___, encoding=___) as f:  # TODO: 'r', 'utf-8'
            return ___.___(f)  # TODO: json.load(f)
    return []

# TODO: JSON 파일 쓰기 함수 완성
def save_samples(samples):
    """리스트를 samples.json 파일에 저장"""
    os.makedirs(DATA_DIR, exist_ok=True)

    with open(SAMPLES_FILE, ___, encoding=___) as f:  # TODO: 'w', 'utf-8'
        ___.___(___, ___, ensure_ascii=___, indent=___)
        # TODO: json.dump(samples, f, ensure_ascii=False, indent=2)

@app.route('/')
def home():
    return """
    <h1>JSON File I/O 실습</h1>
    <p>GET /api/samples - 샘플 목록</p>
    <p>POST /api/samples - 샘플 추가 (Postman)</p>
    """

# TODO: GET /api/samples 라우트 완성
# load_samples()로 데이터를 읽어서 JSON으로 반환
___
def get_samples():
    samples = ___()  # TODO: load_samples() 호출

    return jsonify({
        "success": ___,
        "count": ___,     # TODO: len(samples)
        "data": ___       # TODO: samples
    })

# TODO: POST /api/samples 라우트 완성
# request.json으로 데이터를 받아서 파일에 추가
___
def create_sample():
    data = ___.___  # TODO: request.json

    if not data:
        return jsonify({"error": "데이터가 필요합니다"}), 400

    samples = load_samples()

    # TODO: 새 ID 생성 (현재 최대 ID + 1)
    # 힌트: max([s['id'] for s in samples], default=0) + 1
    new_id = ___

    # TODO: 새 샘플 객체 생성
    new_sample = {
        "id": ___,
        "email": data.get(___),    # TODO: 'email'
        "body": data.get(___),     # TODO: 'body'
        "label": data.get(___),    # TODO: 'label'
    }

    # TODO: samples 리스트에 추가
    samples.___(new_sample)

    # TODO: 파일에 저장
    ___(samples)

    return jsonify({
        "success": True,
        "data": new_sample
    }), ___  # TODO: 201

if __name__ == '__main__':
    print(f"📁 데이터 파일: {SAMPLES_FILE}")
    app.run(debug=True, port=5000)
