# 01. Hello Flask

Flask 설치, 기본 서버 실행, 라우팅

## Flask

Python 웹 서버 프레임워크

## 라우팅

URL 경로와 함수 연결

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello Flask!"

app.run(debug=True, port=5000)
```

동작:
- `http://localhost:5000/` 접속
- `@app.route('/')` 찾기
- `home()` 함수 실행
- `"Hello Flask!"` 반환

## 설치

```bash
pip install flask
```
