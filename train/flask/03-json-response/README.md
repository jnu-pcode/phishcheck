# 03. JSON Response

## 학습 목표
JSON 형식 응답, 상태 코드 설정, API 응답 구조화

⏱️ **예상 시간**: 30-40분

---

## 핵심 개념

### JSON이란?
JavaScript Object Notation - 데이터를 주고받을 때 사용하는 표준 형식

```json
{
  "status": "success",
  "data": {
    "name": "홍길동",
    "score": 85
  }
}
```

### jsonify 사용

**일반 문자열 반환 (지금까지):**
```python
return "Hello"  # Content-Type: text/html
```

**JSON 반환 (이번 단계):**
```python
from flask import jsonify

@app.route('/api/user')
def get_user():
    return jsonify({
        "name": "홍길동",
        "age": 25
    })  # Content-Type: application/json
```

### HTTP 상태 코드

| 코드 | 의미 | 사용 예시 |
|------|------|----------|
| **200** | OK | 성공 |
| **201** | Created | 생성 성공 |
| **400** | Bad Request | 잘못된 요청 |
| **404** | Not Found | 없음 |
| **500** | Internal Server Error | 서버 에러 |

```python
# 상태 코드와 함께 반환
return jsonify({"error": "잘못된 요청"}), 400
```

### API 응답 패턴

**성공 응답:**
```python
{
    "success": true,
    "data": { ... },
    "message": "처리 완료"
}
```

**에러 응답:**
```python
{
    "success": false,
    "error": "에러 메시지",
    "code": "ERROR_CODE"
}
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
- http://localhost:5000/api/status
- http://localhost:5000/api/user/1
- POST http://localhost:5000/api/check (Postman)

### 2. Practice 코드 작성
`practice/app.py` 빈칸 채우기

**핵심 과제:**
- `jsonify` import 및 사용
- 딕셔너리를 JSON으로 변환
- 상태 코드 설정
- 구조화된 응답 만들기

### 3. 테스트 방법

**브라우저:**
```
http://localhost:5000/api/info
```

**Postman (POST):**
```
POST http://localhost:5000/api/scan
Body: {"url": "http://bit.ly/suspicious"}
```

**응답 확인:**
- Headers에서 `Content-Type: application/json` 확인
- 올바른 JSON 형식인지 확인
- 상태 코드가 의도대로 반환되는지 확인

---

## 다음 단계

✅ 완료 후 → `04-json-file-io`
- JSON 파일 읽기/쓰기
- 데이터 저장 및 불러오기
- 샘플 데이터 관리
