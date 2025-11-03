# 07. Phishing API

전체 통합 - 완전한 피싱 탐지 API

## 시스템 구조

```
클라이언트 요청
    ↓
Flask API 서버
    ↓
1. 요청 검증
    ↓
2. 텍스트 분석
    ↓
3. 규칙 엔진
    ↓
4. 점수 계산 및 등급 판정
    ↓
5. 결과 저장
    ↓
6. JSON 응답
```

## 통합 기능

- Flask 기본 (01)
- Request Handling (02)
- JSON Response (03)
- JSON File I/O (04)
- Text Analysis (05)
- Rule Engine (06)

## API 명세

POST /api/scan - 이메일 피싱 검사

요청:
```json
{
  "email": "sender@example.com",
  "body": "긴급! 계정 확인이 필요합니다.",
  "links": ["http://bit.ly/abc123"]
}
```

응답:
```json
{
  "scan_id": "uuid-string",
  "score": 75,
  "risk_level": "위험",
  "matched_rules": [
    {
      "rule_id": "URGENT_KEYWORD",
      "message": "긴급 키워드 발견",
      "evidence": "긁급",
      "weight": 12
    },
    {
      "rule_id": "SHORT_URL",
      "message": "단축 URL 사용",
      "evidence": "bit.ly",
      "weight": 15
    }
  ],
  "extracted": {
    "urls": ["http://bit.ly/abc123"],
    "emails": ["sender@example.com"]
  }
}
```

GET /api/scans - 검사 이력 조회
GET /api/scans/:id - 특정 검사 결과 조회
GET /api/stats - 통계 정보
