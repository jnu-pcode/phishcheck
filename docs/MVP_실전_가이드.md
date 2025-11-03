# PhishCheck MVP 구현 가이드

## 1. 요구사항 명세서

### 기능 요구사항

**필수 기능**
- 이메일 발신자 주소 입력
- 이메일 본문 입력
- 피싱 점수 계산 (0-100점)
- 위험도 등급 표시 (낮음/주의/위험)
- 감지된 규칙 목록 표시

**선택 기능**
- 검사 이력 저장
- 이력 조회
- 통계 정보

### 비기능 요구사항

**성능**
- 응답 시간: 1초 이내
- 동시 사용자: 10명

**데이터**
- 저장 방식: JSON 파일
- 인코딩: UTF-8

**보안**
- CORS 설정 필수
- 입력 데이터 검증

## 2. 사용자 흐름 명세서

### 메인 시나리오

```
1. 사용자가 웹페이지 접속
   ↓
2. 발신자 이메일 입력
   ↓
3. 이메일 본문 입력
   ↓
4. "피싱 검사" 버튼 클릭
   ↓
5. 로딩 표시 (1초 이내)
   ↓
6. 결과 화면 표시
   - 점수 (큰 글씨)
   - 위험도 배지 (색상: 낮음=초록, 주의=주황, 위험=빨강)
   - 감지된 규칙 목록
   ↓
7. "새로운 검사" 버튼으로 초기화
```

### 에러 시나리오

```
입력 누락 → 경고 메시지
API 오류 → 에러 메시지 표시
네트워크 오류 → 재시도 안내
```

## 3. API 명세서

### POST /api/scan

이메일 피싱 검사

**요청**
```json
{
  "email": "sender@example.com",
  "body": "이메일 본문 내용"
}
```

필수 필드:
- `email`: 발신자 이메일 (string)
- `body`: 이메일 본문 (string)

**응답 (성공 200)**
```json
{
  "success": true,
  "data": {
    "scan_id": "uuid",
    "score": 75,
    "risk_level": "위험",
    "matched_rules": [
      {
        "rule_id": "SHORT_URL",
        "message": "단축 URL 사용",
        "weight": 15
      }
    ],
    "timestamp": "2025-11-03T10:30:00"
  }
}
```

**응답 (에러 400)**
```json
{
  "success": false,
  "error": "필수 필드 누락"
}
```

### GET /api/scans (선택)

검사 이력 조회

**응답**
```json
{
  "success": true,
  "data": [
    {
      "scan_id": "uuid",
      "email": "sender@example.com",
      "score": 75,
      "risk_level": "위험",
      "timestamp": "2025-11-03T10:30:00"
    }
  ]
}
```

## 4. 탐지 규칙 및 점수 산정 기준서

### 규칙 정의

**data/rules.json 구조**
```json
[
  {
    "rule_id": "SHORT_URL",
    "type": "url",
    "pattern": "(bit\\.ly|t\\.co|tinyurl\\.com)",
    "weight": 15,
    "message": "단축 URL 사용"
  },
  {
    "rule_id": "SUSPICIOUS_TLD",
    "type": "domain",
    "pattern": "\\.(top|xyz|icu)$",
    "weight": 20,
    "message": "의심스러운 도메인"
  },
  {
    "rule_id": "URGENT_KEYWORD",
    "type": "keyword",
    "keywords": ["긴급", "즉시", "계정 정지", "확인 필요"],
    "weight": 12,
    "message": "긴급 키워드"
  }
]
```

**규칙 타입**
- `keyword`: 키워드 리스트 매칭
- `url`: URL 패턴 정규표현식
- `domain`: 도메인 패턴 정규표현식

### 점수 산정 기준

**가중치 등급**
```
높은 위험 (20-30점): 의심스러운 도메인, 푸니코드 사용
중간 위험 (10-15점): 단축 URL, 긴급 키워드
낮은 위험 (5-10점): 특수문자 과다, 오타
```

**점수 합산**
```
총점 = Σ(매칭된 규칙의 weight)
최대 점수 = 100점
```

**위험도 등급**
```
0-29점: 낮음 (초록)
30-69점: 주의 (주황)
70-100점: 위험 (빨강)
```

## 5. 프로젝트 구조

```
phishcheck/
├─ backend/
│  ├─ app.py                 # Flask 메인 서버
│  ├─ services/
│  │  ├─ rule_engine.py      # 규칙 엔진
│  │  └─ file_manager.py     # 파일 I/O
│  └─ data/
│     └─ rules.json          # 탐지 규칙
├─ frontend/
│  ├─ src/
│  │  ├─ App.js              # 메인 앱
│  │  ├─ components/
│  │  │  ├─ EmailForm.js     # 입력 폼
│  │  │  └─ ResultDisplay.js # 결과 화면
│  │  └─ api/
│  │     └─ phishcheck.js    # API 호출
│  └─ public/
│     └─ index.html
└─ data/
   └─ scans.json             # 검사 이력
```

## 6. 구현 순서

### 백엔드 (Flask)

**1단계: 기본 API 서버**
- Flask 앱 생성
- CORS 설정
- `/api/scan` 엔드포인트 (빈 응답)

**2단계: 규칙 엔진**
- `rules.json` 파일 작성
- `rule_engine.py`: 규칙 로드, 점수 계산, 등급 판정
- 각 규칙 타입별 체크 로직

**3단계: API 완성**
- `/api/scan`에 규칙 엔진 연동
- 요청 검증
- 응답 구조화

**4단계: 데이터 저장 (선택)**
- `file_manager.py`: 검사 결과 저장
- `/api/scans` 엔드포인트

### 프론트엔드 (React)

**1단계: 기본 UI**
- `EmailForm.js`: 입력 폼 (email, body)
- 폼 상태 관리 (useState)

**2단계: API 연동**
- `phishcheck.js`: fetch 함수
- 로딩/에러 상태 관리

**3단계: 결과 표시**
- `ResultDisplay.js`: 점수, 위험도, 규칙 목록
- 동적 색상 적용

**4단계: 통합**
- `App.js`에서 전체 흐름 연결
- 새로운 검사 기능

## 7. 팀 협업 방안

### 역할 분담 (4명 기준)

**백엔드 A**
- Flask 서버 기본 구조
- API 엔드포인트

**백엔드 B**
- 규칙 엔진 구현
- 파일 I/O

**프론트엔드 A**
- 입력 폼 컴포넌트
- API 연동

**프론트엔드 B**
- 결과 화면 컴포넌트
- UI/UX

### Git 브랜치 전략

```bash
main (프로덕션)
  ↓
develop (개발)
  ↓
feature/backend-api (백엔드 A)
feature/rule-engine (백엔드 B)
feature/form-ui (프론트엔드 A)
feature/result-ui (프론트엔드 B)
```

### 통합 테스트 시나리오

**시나리오 1: 정상 이메일**
```
입력: email="normal@company.com", body="회의 안내"
예상: score < 30, risk_level="낮음"
```

**시나리오 2: 피싱 이메일**
```
입력: email="phish@bad.top", body="긴급! 계정 정지 http://bit.ly/abc"
예상: score >= 70, risk_level="위험"
매칭 규칙: SUSPICIOUS_TLD, URGENT_KEYWORD, SHORT_URL
```

**시나리오 3: 의심 이메일**
```
입력: email="sender@example.com", body="즉시 확인하세요"
예상: 30 <= score < 70, risk_level="주의"
```

## 8. 완성 체크리스트

### 백엔드
- [ ] Flask 서버 실행 (포트 5000)
- [ ] CORS 설정
- [ ] `/api/scan` POST 요청 처리
- [ ] 규칙 최소 3개 작동
- [ ] 점수 계산 정확도
- [ ] JSON 응답 형식

### 프론트엔드
- [ ] 입력 폼 동작
- [ ] API 호출 성공
- [ ] 로딩 상태 표시
- [ ] 결과 화면 표시
- [ ] 점수/위험도 색상 표시
- [ ] 규칙 목록 표시

### 통합
- [ ] 백엔드-프론트엔드 연동
- [ ] 정상/피싱 이메일 테스트
- [ ] 에러 처리 확인

## 9. 실행 방법

백엔드:
```bash
cd backend
pip install -r requirements.txt
python app.py
```

프론트엔드:
```bash
cd frontend
npm install
npm start
```

접속: http://localhost:3000

## 10. 문제 해결

**CORS 에러**
- `backend/app.py`에 `CORS(app)` 추가
- `flask-cors` 패키지 설치

**연결 거부**
- 백엔드 서버 실행 확인
- 포트 5000 사용 중 확인

**JSON 파싱 에러**
- API 응답 형식 확인
- Content-Type 헤더 확인
