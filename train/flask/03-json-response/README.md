# 03. JSON Response

JSON 형식 응답, 상태 코드, API 응답 구조화

## JSON

데이터 교환 표준 형식

```json
{
  "status": "success",
  "data": {
    "name": "홍길동",
    "score": 85
  }
}
```

## jsonify

```python
from flask import jsonify

@app.route('/api/user')
def get_user():
    return jsonify({
        "name": "홍길동",
        "age": 25
    })
```

## 상태 코드

| 코드 | 의미 | 사용 |
|------|------|------|
| 200 | OK | 성공 |
| 201 | Created | 생성 성공 |
| 400 | Bad Request | 잘못된 요청 |
| 404 | Not Found | 없음 |
| 500 | Server Error | 서버 에러 |

```python
return jsonify({"error": "잘못된 요청"}), 400
```

## 응답 패턴

성공:
```python
{
    "success": true,
    "data": { ... },
    "message": "처리 완료"
}
```

에러:
```python
{
    "success": false,
    "error": "에러 메시지",
    "code": "ERROR_CODE"
}
```
