# 02. Request Handling

GET/POST 요청 처리, URL 파라미터, JSON 데이터

## HTTP 메소드

| 메소드 | 용도 | 데이터 위치 |
|--------|------|------------|
| GET | 조회 | URL 파라미터 |
| POST | 생성 | Request Body |

## GET - URL 파라미터

```python
from flask import request

@app.route('/search')
def search():
    keyword = request.args.get('keyword', '기본값')
    return f"검색어: {keyword}"
```

사용:
```
http://localhost:5000/search?keyword=피싱&count=10
```

## POST - JSON 데이터

```python
@app.route('/check', methods=['POST'])
def check():
    data = request.json
    email = data.get('email')
    return f"이메일: {email}"
```

테스트:
```bash
curl -X POST http://localhost:5000/check \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}'
```
