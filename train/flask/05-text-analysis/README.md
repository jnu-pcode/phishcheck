# 05. Text Analysis

문자열 검색, 키워드 매칭, 정규표현식

## 문자열 검색

기본:
```python
text = "긴급 조치가 필요합니다"

if "긴급" in text:
    print("의심 키워드 발견!")
```

여러 키워드:
```python
keywords = ["긴급", "즉시", "계정 정지"]
found = [kw for kw in keywords if kw in text]
```

## 정규표현식

```python
import re

# 이메일
text = "연락처: test@example.com"
emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)

# URL
text = "링크: http://bit.ly/abc123"
urls = re.findall(r'https?://[^\s]+', text)
```

패턴:
| 패턴 | 의미 | 예시 |
|------|------|------|
| `\d` | 숫자 | `\d{3}` → 3자리 숫자 |
| `\w` | 문자 | `\w+` → 단어 |
| `+` | 1개 이상 | `a+` → a, aa, aaa |
| `*` | 0개 이상 | `a*` → "", a, aa |
| `.` | 모든 문자 | `a.c` → abc, a1c |

## 대소문자 무시

```python
# lower()
if "urgent" in text.lower():
    ...

# re.IGNORECASE
if re.search(r'urgent', text, re.IGNORECASE):
    ...
```

## 자주 쓰는 패턴

이메일:
```python
re.findall(r'[\w\.-]+@[\w\.-]+', text)
```

URL:
```python
re.findall(r'https?://[^\s]+', text)
```

전화번호:
```python
re.findall(r'\d{3}-\d{4}-\d{4}', text)
```

단축 URL:
```python
short_url = r'(bit\.ly|t\.co|tinyurl\.com)'
if re.search(short_url, url):
    print("단축 URL 감지!")
```
