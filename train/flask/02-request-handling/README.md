# 02. Request Handling

## 학습 목표
GET/POST 요청 처리, URL 파라미터와 JSON 데이터 받기

⏱️ **예상 시간**: 30-40분

---

## 핵심 개념

### HTTP 메소드

| 메소드 | 용도 | 데이터 위치 |
|--------|------|------------|
| **GET** | 조회, 검색 | URL 파라미터 |
| **POST** | 생성, 전송 | Request Body |

### GET 요청 - URL 파라미터

```python
from flask import request

@app.route('/search')
def search():
    keyword = request.args.get('keyword', '기본값')
    return f"검색어: {keyword}"
```

**사용 예시:**
```
http://localhost:5000/search?keyword=피싱&count=10
                              ↑ URL 파라미터
```

### POST 요청 - JSON 데이터

```python
@app.route('/check', methods=['POST'])
def check():
    data = request.json
    email = data.get('email')
    return f"이메일: {email}"
```

**사용 예시:**
```bash
curl -X POST http://localhost:5000/check \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}'
```

---

## 실습 단계

### 1. Example 코드 이해
`example/app.py` 실행
```bash
cd example
python app.py
```

**테스트:**
- GET: http://localhost:5000/greet?name=홍길동
- GET: http://localhost:5000/calculate?a=10&b=5&op=add
- POST: Postman으로 `/check` 테스트

### 2. Practice 코드 작성
`practice/app.py` 빈칸 채우기

**핵심 과제:**
- `request` import
- `request.args.get()` 사용
- `request.json` 사용
- `methods=['POST']` 설정

### 3. 테스트 방법

**브라우저 (GET):**
```
http://localhost:5000/greet?name=홍길동
```

**Postman (POST):**
1. Method: POST 선택
2. URL: `http://localhost:5000/analyze`
3. Body → raw → JSON 선택
4. 입력: `{"text": "긴급 조치가 필요합니다"}`
5. Send 클릭

**curl (POST):**
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text":"긴급 조치가 필요합니다"}'
```

---

## 다음 단계

✅ 완료 후 → `03-json-response`
- JSON 형식으로 응답 보내기
- 상태 코드 설정
- 구조화된 API 응답
