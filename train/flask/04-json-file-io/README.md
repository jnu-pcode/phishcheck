# 04. JSON File I/O

## 학습 목표
JSON 파일 읽기/쓰기, 데이터 저장 및 불러오기

⏱️ **예상 시간**: 30-40분

---

## 핵심 개념

### JSON 파일이란?
데이터를 파일로 저장할 때 사용하는 형식

**예시: `data/samples.json`**
```json
[
  {
    "id": 1,
    "email": "phishing@bad.com",
    "label": "phishing"
  },
  {
    "id": 2,
    "email": "normal@good.com",
    "label": "normal"
  }
]
```

### JSON 파일 읽기

```python
import json

# 파일 읽기
with open('data/samples.json', 'r', encoding='utf-8') as f:
    data = json.load(f)  # 파일 → Python 객체

print(data)  # 리스트 또는 딕셔너리
```

### JSON 파일 쓰기

```python
import json

data = [
    {"id": 1, "name": "홍길동"},
    {"id": 2, "name": "김철수"}
]

# 파일 쓰기
with open('data/output.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    # ensure_ascii=False: 한글 깨짐 방지
    # indent=2: 들여쓰기 (가독성)
```

### 파일 존재 여부 확인

```python
import os

if os.path.exists('data/file.json'):
    # 파일이 있으면 읽기
    with open('data/file.json', 'r') as f:
        data = json.load(f)
else:
    # 없으면 빈 리스트
    data = []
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
- GET `/api/samples` - 샘플 목록 조회
- POST `/api/samples` - 새 샘플 추가
- GET `/api/samples/<id>` - 특정 샘플 조회
- DELETE `/api/samples/<id>` - 샘플 삭제

### 2. Practice 코드 작성
`practice/app.py` 빈칸 채우기

**핵심 과제:**
- `json` 모듈 import
- `json.load()` 파일 읽기
- `json.dump()` 파일 쓰기
- 데이터 추가/삭제 구현

### 3. 테스트 방법

**Postman으로 CRUD 테스트:**

**1. 목록 조회 (Read):**
```
GET http://localhost:5000/api/samples
```

**2. 추가 (Create):**
```
POST http://localhost:5000/api/samples
Body: {
  "email": "test@phishing.com",
  "body": "긴급 조치 필요",
  "label": "phishing"
}
```

**3. 조회 (Read One):**
```
GET http://localhost:5000/api/samples/1
```

**4. 삭제 (Delete):**
```
DELETE http://localhost:5000/api/samples/1
```

---

## 파일 경로 주의사항

### 상대 경로 vs 절대 경로
```python
# ❌ 상대 경로 (실행 위치에 따라 달라짐)
with open('data/file.json', 'r') as f:
    ...

# ✅ 절대 경로 (권장)
import os
BASE_DIR = os.path.dirname(__file__)
file_path = os.path.join(BASE_DIR, 'data', 'file.json')
```

### 한글 깨짐 방지
```python
# encoding='utf-8' 필수!
with open('file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
```

---

## 다음 단계

✅ 완료 후 → `05-text-analysis`
- 문자열 검색 및 키워드 매칭
- 정규표현식 사용
- 피싱 키워드 탐지
