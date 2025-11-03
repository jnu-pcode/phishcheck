# 06. Rule Engine

규칙 기반 점수 계산, 가중치 합산, 피싱 탐지 엔진

## 규칙 엔진

정의된 규칙에 따라 점수 계산

예시:
```
규칙 1: 단축 URL 포함 → +15점
규칙 2: "긴급" 키워드 → +10점
규칙 3: .top 도메인 → +20점

총점: 45점 → "주의" 등급
```

## 규칙 구조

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

## 점수 계산

```python
def calculate_score(data, rules):
    score = 0
    matched_rules = []

    for rule in rules:
        if rule['check'](data):
            score += rule['weight']
            matched_rules.append(rule)

    return score, matched_rules
```

## 등급 분류

```python
def get_risk_level(score):
    if score < 30:
        return "낮음"
    elif score < 70:
        return "주의"
    else:
        return "위험"
```

## 규칙 JSON 파일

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

## 가중치 설정

```
높은 위험 (20-30점): .top 도메인, 푸니코드
중간 위험 (10-15점): 단축 URL, 긴급 키워드
낮은 위험 (5-10점): 특수문자 많음
```

## 증거 수집

```python
{
    "rule_id": "URGENT_KW",
    "message": "긴급 키워드 발견",
    "evidence": "긴급",
    "weight": 10
}
```
