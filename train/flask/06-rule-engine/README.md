# 06. Rule Engine

## 학습 목표
규칙 기반 점수 계산, 가중치 합산, 피싱 탐지 엔진 구현

⏱️ **예상 시간**: 40-50분

---

## 핵심 개념

### 규칙 엔진이란?
정의된 규칙에 따라 점수를 계산하고 판정하는 시스템

**예시:**
```
규칙 1: 단축 URL 포함 → +15점
규칙 2: "긴급" 키워드 → +10점
규칙 3: .top 도메인 → +20점

총점: 45점 → "주의" 등급
```

### 규칙 구조

```python
rules = [
    {
        "id": "SHORT_URL",
        "name": "단축 URL 사용",
        "weight": 15,
        "check": lambda data: "bit.ly" in data['url']
    },
    {
        "id": "URGENT_KEYWORD",
        "name": "긴급 키워드",
        "weight": 10,
        "check": lambda data: "긴급" in data['body']
    }
]
```

### 점수 계산

```python
def calculate_score(data, rules):
    score = 0
    matched_rules = []

    for rule in rules:
        if rule['check'](data):  # 규칙 적용
            score += rule['weight']
            matched_rules.append(rule)

    return score, matched_rules
```

### 등급 분류

```python
def get_risk_level(score):
    if score < 30:
        return "낮음"
    elif score < 70:
        return "주의"
    else:
        return "위험"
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
```
POST http://localhost:5000/api/scan
Body: {
  "email": "phish@bad.top",
  "body": "긴급! 계정이 정지됩니다.",
  "url": "http://bit.ly/suspicious"
}
```

### 2. Practice 코드 작성
`practice/app.py` 빈칸 채우기

**핵심 과제:**
- 규칙 정의하기
- 규칙 체크 함수 작성
- 점수 합산
- 등급 분류

### 3. 규칙 JSON 파일

`data/rules.json`:
```json
[
  {
    "rule_id": "SHORT_URL",
    "type": "url",
    "pattern": "(bit\\.ly|t\\.co)",
    "weight": 15,
    "message": "단축 URL 사용"
  }
]
```

---

## 규칙 설계 원칙

### 1. 가중치 설정
```
높은 위험 (20-30점): .top 도메인, 푸니코드
중간 위험 (10-15점): 단축 URL, 긴급 키워드
낮은 위험 (5-10점): 특수문자 많음
```

### 2. 규칙 조합
```python
# 여러 규칙이 매칭되면 점수 합산
규칙 A: +15점
규칙 B: +10점
규칙 C: +20점
------
총합: 45점 (최대 100점)
```

### 3. 증거 수집
```python
{
    "rule_id": "URGENT_KW",
    "message": "긴급 키워드 발견",
    "evidence": "긴급",  # 실제 발견된 내용
    "weight": 10
}
```

---

## 다음 단계

✅ 완료 후 → `07-phishing-api`
- 전체 기능 통합
- 완전한 피싱 탐지 API
- 프로젝트 완성!
