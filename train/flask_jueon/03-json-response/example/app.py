# Flask 03 - JSON Response (완성 코드)
# JSON 형식으로 응답을 보내고 상태 코드를 설정하는 방법을 배웁니다.

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Flask 03 - JSON Response</h1>
    <h2>테스트 URL:</h2>
    <ul>
        <li><a href="/api/status">GET /api/status</a></li>
        <li><a href="/api/user/1">GET /api/user/1</a></li>
        <li><a href="/api/users">GET /api/users</a></li>
        <li>POST /api/check (Postman으로 테스트)</li>
    </ul>
    """

# 기본 JSON 응답
@app.route('/api/status')
def api_status():
    """
    가장 간단한 JSON 응답
    """
    return jsonify({
        "status": "running",
        "version": "1.0.0",
        "timestamp": "2024-11-03"
    })

# 동적 경로 + JSON 응답
@app.route('/api/user/<int:user_id>')
def get_user(user_id):
    """
    URL에서 user_id를 받아서 JSON으로 반환
    """
    # 실제로는 DB에서 조회하지만, 여기서는 예시 데이터 사용
    users = {
        1: {"name": "홍길동", "email": "hong@example.com"},
        2: {"name": "김철수", "email": "kim@example.com"},
        3: {"name": "이영희", "email": "lee@example.com"}
    }

    user = users.get(user_id)

    if user:
        return jsonify({
            "success": True,
            "data": user
        })
    else:
        # 404 상태 코드와 함께 에러 메시지 반환
        return jsonify({
            "success": False,
            "error": "사용자를 찾을 수 없습니다"
        }), 404

# 리스트 데이터를 JSON으로 반환
@app.route('/api/users')
def get_users():
    """
    여러 사용자 목록을 JSON 배열로 반환
    """
    users = [
        {"id": 1, "name": "홍길동"},
        {"id": 2, "name": "김철수"},
        {"id": 3, "name": "이영희"}
    ]

    return jsonify({
        "success": True,
        "count": len(users),
        "data": users
    })

# POST 요청 + JSON 응답 + 상태 코드
@app.route('/api/check', methods=['POST'])
def check_url():
    """
    URL을 검사하고 구조화된 JSON 응답 반환
    """
    data = request.json

    if not data or 'url' not in data:
        return jsonify({
            "success": False,
            "error": "URL이 필요합니다",
            "code": "MISSING_URL"
        }), 400  # Bad Request

    url = data['url']

    # 간단한 의심 URL 체크
    suspicious_domains = ['bit.ly', 't.co', 'tinyurl.com']
    is_suspicious = any(domain in url for domain in suspicious_domains)

    if is_suspicious:
        return jsonify({
            "success": True,
            "data": {
                "url": url,
                "status": "suspicious",
                "risk_score": 75,
                "reason": "단축 URL이 감지되었습니다"
            }
        }), 200
    else:
        return jsonify({
            "success": True,
            "data": {
                "url": url,
                "status": "safe",
                "risk_score": 10,
                "reason": "정상 URL입니다"
            }
        }), 200

# 리소스 생성 (201 Created)
@app.route('/api/report', methods=['POST'])
def create_report():
    """
    새로운 리포트 생성
    201 Created 상태 코드 사용
    """
    data = request.json

    if not data:
        return jsonify({
            "success": False,
            "error": "데이터가 필요합니다"
        }), 400

    # 실제로는 DB에 저장하지만 여기서는 시뮬레이션
    report_id = 12345

    return jsonify({
        "success": True,
        "message": "리포트가 생성되었습니다",
        "data": {
            "id": report_id,
            "status": "created"
        }
    }), 201  # Created

# 상세한 에러 응답
@app.route('/api/validate', methods=['POST'])
def validate_data():
    """
    데이터 검증 및 상세 에러 메시지
    """
    data = request.json

    errors = []

    if not data:
        return jsonify({
            "success": False,
            "error": "데이터가 없습니다"
        }), 400

    # 필드별 검증
    if 'email' not in data:
        errors.append({"field": "email", "message": "이메일이 필요합니다"})
    elif '@' not in data.get('email', ''):
        errors.append({"field": "email", "message": "올바른 이메일 형식이 아닙니다"})

    if 'body' not in data:
        errors.append({"field": "body", "message": "본문이 필요합니다"})
    elif len(data.get('body', '')) < 10:
        errors.append({"field": "body", "message": "본문은 10자 이상이어야 합니다"})

    if errors:
        return jsonify({
            "success": False,
            "error": "검증 실패",
            "details": errors
        }), 400

    return jsonify({
        "success": True,
        "message": "검증 성공"
    }), 200

# 에러 핸들러 - 모든 404 에러를 JSON으로 반환
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": "요청한 리소스를 찾을 수 없습니다",
        "code": "NOT_FOUND"
    }), 404

# 에러 핸들러 - 모든 500 에러를 JSON으로 반환
@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "success": False,
        "error": "서버 내부 오류가 발생했습니다",
        "code": "INTERNAL_ERROR"
    }), 500

if __name__ == '__main__':
    print("🚀 Flask 서버 시작!")
    print("-" * 60)
    print("📍 GET 요청 테스트:")
    print("   http://localhost:5000/api/status")
    print("   http://localhost:5000/api/user/1")
    print("   http://localhost:5000/api/users")
    print()
    print("📍 POST 요청 테스트 (Postman):")
    print("   POST http://localhost:5000/api/check")
    print('   Body: {"url":"http://bit.ly/abc123"}')
    print()
    print("   POST http://localhost:5000/api/validate")
    print('   Body: {"email":"test@example.com","body":"테스트 메시지입니다"}')
    print("-" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)
