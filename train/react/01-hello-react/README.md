# 01. Hello React

React 기본, JSX 문법, 컴포넌트, 렌더링

## React

JavaScript UI 라이브러리

## JSX

JavaScript에 HTML을 섞어 쓰는 문법

```jsx
const element = <h1>Hello React!</h1>;
```

## 컴포넌트

```jsx
function Welcome() {
  return <h1>안녕하세요!</h1>;
}
```

## 렌더링

```jsx
const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<Welcome />);
```

## JSX 규칙

하나의 부모 요소:
```jsx
return (
  <div>
    <h1>제목</h1>
    <p>내용</p>
  </div>
);
```

JavaScript 표현식:
```jsx
const name = "홍길동";
return <h1>안녕하세요, {name}님!</h1>;
```

className 사용:
```jsx
<div className="container">내용</div>
```

닫는 태그 필수:
```jsx
<img src="photo.jpg" />
<input type="text" />
```

## CDN vs Create React App

CDN (학습용):
- 설치 없이 바로 시작
- HTML 파일 하나로 완결

Create React App (실전):
```bash
npx create-react-app my-app
cd my-app
npm start
```
