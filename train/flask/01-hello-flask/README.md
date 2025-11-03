# 01. Hello Flask

## 학습 목표
Flask 설치, 기본 서버 실행, 라우팅(URL과 함수 연결) 이해

⏱️ **예상 시간**: 30-40분

---

## 핵심 개념

### Flask란?
Python으로 웹 서버를 만드는 가벼운 프레임워크

### 라우팅(Routing)
URL 경로와 함수를 연결하는 것

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')           # URL 경로 지정
def home():               # 실행될 함수
    return "Hello Flask!"

app.run(debug=True, port=5000)
```

**동작 원리:**
- `http://localhost:5000/` 접속
- `@app.route('/')` 찾기
- `home()` 함수 실행
- `"Hello Flask!"` 반환

---

## 실습 단계

### 1. Example 코드 이해
`example/app.py` 실행 및 코드 분석
```bash
cd example
python app.py
```

브라우저에서 테스트:
- http://localhost:5000/
- http://localhost:5000/info
- http://localhost:5000/user/홍길동

### 2. Practice 코드 작성
`practice/app.py` 빈칸 채우기

**핵심 과제:**
- Flask import
- 앱 생성
- `/` 라우트 추가
- `/about` 라우트 추가

### 3. 실행 및 확인
```bash
cd practice
python app.py
```

---

## 설치

```bash
pip install flask
# 또는
pip install -r requirements.txt
```

---

## 다음 단계

✅ 완료 후 → `02-request-handling`
- GET/POST 요청 처리
- URL 파라미터, JSON 데이터 받기
