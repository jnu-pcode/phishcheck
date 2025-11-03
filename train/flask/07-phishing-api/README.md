# 07. Phishing API - 전체 통합

## 학습 목표
지금까지 배운 내용을 통합하여 완전한 피싱 탐지 API 완성

⏱️ **예상 시간**: 40-50분

---

## 전체 시스템 구조

```
클라이언트 요청
    ↓
Flask API 서버
    ↓
1. 요청 검증 (Request Handling)
    ↓
2. 텍스트 분석 (Text Analysis)
    ↓
3. 규칙 엔진 (Rule Engine)
    ↓
4. 점수 계산 및 등급 판정
    ↓
5. 결과 저장 (JSON File I/O)
    ↓
6. JSON 응답 (JSON Response)
```

---

## 통합 기능

### 1단계 복습: Flask 기본
- 라우팅, 서버 실행

### 2단계 복습: Request Handling
- GET/POST 요청 처리
- JSON 데이터 받기

### 3단계 복습: JSON Response
- jsonify로 응답
- 상태 코드 설정

### 4단계 복습: JSON File I/O
- 검사 결과 저장
- 이력 조회

### 5단계 복습: Text Analysis
- URL, 이메일 추출
- 키워드 검색

### 6단계 복습: Rule Engine
- 규칙 기반 점수 계산
- 위험도 판정

---

## API 명세

### POST /api/scan
**이메일 피싱 검사**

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

### GET /api/scans
**검사 이력 조회**

### GET /api/scans/:id
**특정 검사 결과 조회**

### GET /api/stats
**통계 정보**

---

## 실습 단계

### 1. Example 코드 이해
완전한 피싱 탐지 API 구현 확인

### 2. Practice 코드 작성
핵심 기능 직접 구현:
- 검사 API 완성
- 결과 저장
- 이력 조회

### 3. 통합 테스트
Postman으로 전체 흐름 테스트

---

## 완성 후 활용

### PhishCheck 프로젝트에 적용
```
phishcheck/
├─ backend/
│  ├─ app.py (이 API 사용!)
│  ├─ services/
│  │  ├─ text_analyzer.py
│  │  └─ rule_engine.py
│  └─ data/
│     └─ rules.json
```

### React 프론트엔드 연동
다음 학습 단계: React에서 이 API 호출하기

---

## 축하합니다! 🎉

Flask 백엔드 학습을 완료했습니다!

**배운 내용:**
- ✅ Flask 기본 구조
- ✅ API 설계 및 구현
- ✅ JSON 데이터 처리
- ✅ 파일 I/O
- ✅ 텍스트 분석
- ✅ 규칙 엔진

**다음 단계:**
→ React 학습으로 이동하여 프론트엔드 구현!
