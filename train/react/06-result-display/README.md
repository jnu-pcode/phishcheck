# 06. Result Display

조건부 렌더링, 결과 화면 구성, 동적 스타일

## 조건부 렌더링

```jsx
{isLoading && <p>로딩 중...</p>}
{error && <p>에러: {error}</p>}
{result && <ResultComponent data={result} />}
```

## 동적 스타일

```jsx
const getColor = (level) => {
  if (level === '위험') return '#f44336';
  if (level === '주의') return '#FF9800';
  return '#4CAF50';
};

<div style={{backgroundColor: getColor(riskLevel)}}>
  {riskLevel}
</div>
```
