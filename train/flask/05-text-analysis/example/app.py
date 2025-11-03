# Flask 05 - Text Analysis (완성 코드)
# 문자열 검색, 키워드 매칭, 정규표현식을 사용한 텍스트 분석

from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# 피싱 의심 키워드 목록
SUSPICIOUS_KEYWORDS = [
    "긴급", "즉시", "계정 정지", "확인 필요", "클릭",
    "당첨", "상금", "환급", "비밀번호", "인증"
]

@app.route('/')
def home():
    return """
    <h1>Flask 05 - Text Analysis</h1>
    <h2>API 엔드포인트:</h2>
    <ul>
        <li>POST /api/analyze - 텍스트 분석</li>
        <li>POST /api/find-urls - URL 추출</li>
        <li>POST /api/find-emails - 이메일 추출</li>
        <li>POST /api/check-pattern - 패턴 매칭</li>
    </ul>
    """

# 기본 키워드 검색
@app.route('/api/analyze', methods=['POST'])
def analyze_text():
    """
    텍스트에서 의심 키워드를 찾아서 반환
    """
    data = request.json

    if not data or 'text' not in data:
        return jsonify({"error": "text 필드가 필요합니다"}), 400

    text = data['text']

    # 키워드 검색
    found_keywords = [kw for kw in SUSPICIOUS_KEYWORDS if kw in text]

    # 분석 결과
    result = {
        "text_length": len(text),
        "found_keywords": found_keywords,
        "keyword_count": len(found_keywords),
        "is_suspicious": len(found_keywords) > 0
    }

    return jsonify({
        "success": True,
        "data": result
    })

# URL 추출
@app.route('/api/find-urls', methods=['POST'])
def find_urls():
    """
    텍스트에서 URL을 모두 추출
    정규표현식 사용: http:// 또는 https://로 시작하는 패턴
    """
    data = request.json
    text = data.get('text', '')

    # URL 패턴 (http:// 또는 https://로 시작)
    url_pattern = r'https?://[^\s]+'
    urls = re.findall(url_pattern, text)

    # 단축 URL 체크
    short_url_domains = ['bit.ly', 't.co', 'tinyurl.com', 'goo.gl']
    short_urls = []

    for url in urls:
        for domain in short_url_domains:
            if domain in url:
                short_urls.append(url)
                break

    return jsonify({
        "success": True,
        "data": {
            "all_urls": urls,
            "url_count": len(urls),
            "short_urls": short_urls,
            "has_short_url": len(short_urls) > 0
        }
    })

# 이메일 추출
@app.route('/api/find-emails', methods=['POST'])
def find_emails():
    """
    텍스트에서 이메일 주소를 모두 추출
    """
    data = request.json
    text = data.get('text', '')

    # 이메일 패턴: 문자@문자.문자
    email_pattern = r'[\w\.-]+@[\w\.-]+'
    emails = re.findall(email_pattern, text)

    # 의심스러운 TLD 체크
    suspicious_tlds = ['.top', '.xyz', '.icu', '.click', '.loan']
    suspicious_emails = []

    for email in emails:
        for tld in suspicious_tlds:
            if email.endswith(tld):
                suspicious_emails.append(email)
                break

    return jsonify({
        "success": True,
        "data": {
            "all_emails": emails,
            "email_count": len(emails),
            "suspicious_emails": suspicious_emails,
            "has_suspicious_email": len(suspicious_emails) > 0
        }
    })

# 패턴 매칭 (고급)
@app.route('/api/check-pattern', methods=['POST'])
def check_pattern():
    """
    다양한 패턴을 체크하는 종합 분석
    """
    data = request.json
    text = data.get('text', '')

    results = {}

    # 1. 전화번호 찾기 (010-1234-5678 형식)
    phone_pattern = r'\d{3}-\d{4}-\d{4}'
    results['phones'] = re.findall(phone_pattern, text)

    # 2. 금액 찾기 (숫자+원)
    money_pattern = r'\d+원'
    results['money'] = re.findall(money_pattern, text)

    # 3. 날짜 찾기 (YYYY-MM-DD 또는 YYYY/MM/DD)
    date_pattern = r'\d{4}[-/]\d{2}[-/]\d{2}'
    results['dates'] = re.findall(date_pattern, text)

    # 4. 숫자만 추출
    number_pattern = r'\d+'
    results['numbers'] = re.findall(number_pattern, text)

    # 5. 대문자만 추출 (연속된 대문자 2개 이상)
    uppercase_pattern = r'[A-Z]{2,}'
    results['uppercase_words'] = re.findall(uppercase_pattern, text)

    return jsonify({
        "success": True,
        "data": results
    })

# 종합 피싱 분석
@app.route('/api/full-analysis', methods=['POST'])
def full_analysis():
    """
    모든 분석을 한번에 수행
    """
    data = request.json
    text = data.get('text', '')

    if not text:
        return jsonify({"error": "text가 필요합니다"}), 400

    # 1. 키워드 검사
    found_keywords = [kw for kw in SUSPICIOUS_KEYWORDS if kw in text]

    # 2. URL 추출
    urls = re.findall(r'https?://[^\s]+', text)
    short_url_domains = ['bit.ly', 't.co', 'tinyurl.com']
    has_short_url = any(domain in url for url in urls for domain in short_url_domains)

    # 3. 이메일 추출
    emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)
    suspicious_tlds = ['.top', '.xyz', '.icu']
    has_suspicious_email = any(tld in email for email in emails for tld in suspicious_tlds)

    # 4. 특수문자 비율
    special_chars = len(re.findall(r'[!@#$%^&*()_+]', text))
    special_ratio = special_chars / len(text) if len(text) > 0 else 0

    # 종합 판단
    risk_score = 0
    reasons = []

    if found_keywords:
        risk_score += len(found_keywords) * 10
        reasons.append(f"의심 키워드 {len(found_keywords)}개 발견")

    if has_short_url:
        risk_score += 15
        reasons.append("단축 URL 포함")

    if has_suspicious_email:
        risk_score += 20
        reasons.append("의심스러운 이메일 도메인")

    if special_ratio > 0.1:
        risk_score += 10
        reasons.append("특수문자 비율 높음")

    risk_score = min(risk_score, 100)  # 최대 100점

    # 위험도 등급
    if risk_score < 30:
        risk_level = "낮음"
    elif risk_score < 70:
        risk_level = "주의"
    else:
        risk_level = "위험"

    return jsonify({
        "success": True,
        "data": {
            "text_length": len(text),
            "risk_score": risk_score,
            "risk_level": risk_level,
            "reasons": reasons,
            "details": {
                "keywords": found_keywords,
                "urls": urls,
                "emails": emails,
                "special_char_ratio": round(special_ratio, 2)
            }
        }
    })

if __name__ == '__main__':
    print("🚀 Flask 서버 시작!")
    print("-" * 60)
    print("📍 테스트 (Postman):")
    print("   POST http://localhost:5000/api/analyze")
    print('   Body: {"text":"긴급! 계정 정지됩니다"}')
    print()
    print("   POST http://localhost:5000/api/find-urls")
    print('   Body: {"text":"링크: http://bit.ly/abc123"}')
    print()
    print("   POST http://localhost:5000/api/full-analysis")
    print('   Body: {"text":"전체 분석할 텍스트"}')
    print("-" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)
