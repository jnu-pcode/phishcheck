# 05. Text Analysis

## 학습 목표
문자열 검색, 키워드 매칭, 정규표현식 사용

⏱️ **예상 시간**: 30-40분

---

## 핵심 개념

### 문자열 검색

**기본 검색 (`in` 연산자):**
```python
text = "긴급 조치가 필요합니다"

if "긴급" in text:
    print("의심 키워드 발견!")
```

**여러 키워드 검색:**
```python
keywords = ["긴급", "즉시", "계정 정지"]
found = [kw for kw in keywords if kw in text]
# found = ["긴급"]
```

### 정규표현식 (Regular Expression)

복잡한 패턴을 검색할 때 사용

```python
import re

# 이메일 패턴 찾기
text = "연락처: test@example.com"
emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)
# ['test@example.com']

# URL 패턴 찾기
text = "링크: http://bit.ly/abc123"
urls = re.findall(r'https?://[^\s]+', text)
# ['http://bit.ly/abc123']
```

**자주 쓰는 패턴:**
| 패턴 | 의미 | 예시 |
|------|------|------|
| `\d` | 숫자 | `\d{3}` → 3자리 숫자 |
| `\w` | 문자 | `\w+` → 단어 |
| `+` | 1개 이상 | `a+` → a, aa, aaa |
| `*` | 0개 이상 | `a*` → "", a, aa |
| `.` | 모든 문자 | `a.c` → abc, a1c |

### 대소문자 무시

```python
# 방법 1: lower() 사용
if "urgent" in text.lower():
    ...

# 방법 2: 정규표현식 (re.IGNORECASE)
if re.search(r'urgent', text, re.IGNORECASE):
    ...
```

---

## 실습 단계

### 1. Example 코드 이해
`example/app.py` 실행
```bash
cd example
python app.py
```

**테스트 (Postman):**
```
POST http://localhost:5000/api/analyze
Body: {
  "text": "긴급! 계정이 정지됩니다. http://bit.ly/phish"
}
```

### 2. Practice 코드 작성
`practice/app.py` 빈칸 채우기

**핵심 과제:**
- 키워드 리스트로 검색
- `re.findall()` 사용
- URL, 이메일 패턴 찾기

### 3. 테스트 예시

**키워드 검사:**
```json
{
  "text": "긴급 조치가 필요합니다. 즉시 확인하세요."
}
```

**예상 결과:**
```json
{
  "found_keywords": ["긴급", "즉시"],
  "keyword_count": 2
}
```

---

## 정규표현식 치트시트

### 이메일 찾기
```python
re.findall(r'[\w\.-]+@[\w\.-]+', text)
```

### URL 찾기
```python
re.findall(r'https?://[^\s]+', text)
```

### 전화번호 찾기 (010-1234-5678)
```python
re.findall(r'\d{3}-\d{4}-\d{4}', text)
```

### 단축 URL 체크
```python
short_url_pattern = r'(bit\.ly|t\.co|tinyurl\.com)'
if re.search(short_url_pattern, url):
    print("단축 URL 감지!")
```

---

## 다음 단계

✅ 완료 후 → `06-rule-engine`
- 규칙 기반 점수 계산
- 가중치 합산
- 피싱 탐지 엔진 구현
