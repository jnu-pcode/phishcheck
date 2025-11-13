# 04. JSON File I/O

JSON 파일 읽기/쓰기, 데이터 저장

## JSON 파일

`data/samples.json`:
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

## 파일 읽기

```python
import json

with open('data/samples.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(data)
```

## 파일 쓰기

```python
import json

data = [
    {"id": 1, "name": "홍길동"},
    {"id": 2, "name": "김철수"}
]

with open('data/output.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
```

`ensure_ascii=False`: 한글 깨짐 방지
`indent=2`: 들여쓰기

## 파일 존재 확인

```python
import os

if os.path.exists('data/file.json'):
    with open('data/file.json', 'r') as f:
        data = json.load(f)
else:
    data = []
```

## 절대 경로

```python
import os
BASE_DIR = os.path.dirname(__file__)
file_path = os.path.join(BASE_DIR, 'data', 'file.json')
```
