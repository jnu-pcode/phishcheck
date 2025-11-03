# 03. Props & Components

Props로 데이터 전달, 컴포넌트 재사용

## Props

부모에서 자식으로 데이터 전달

```jsx
// 부모
function App() {
  return <Greeting name="홍길동" age={25} />;
}

// 자식
function Greeting(props) {
  return <h1>안녕하세요, {props.name}님! ({props.age}세)</h1>;
}
```

## Props 받기

props 객체:
```jsx
function UserCard(props) {
  return (
    <div>
      <h2>{props.name}</h2>
      <p>{props.email}</p>
    </div>
  );
}
```

구조 분해:
```jsx
function UserCard({ name, email }) {
  return (
    <div>
      <h2>{name}</h2>
      <p>{email}</p>
    </div>
  );
}
```

## Props vs State

| | Props | State |
|---|-------|-------|
| 출처 | 부모 | 컴포넌트 내부 |
| 변경 | 불가 | 가능 |
| 용도 | 데이터 전달 | 동적 데이터 |

## 재사용

```jsx
function Button({ text, color }) {
  return <button style={{ backgroundColor: color }}>{text}</button>;
}

function App() {
  return (
    <div>
      <Button text="확인" color="blue" />
      <Button text="취소" color="red" />
      <Button text="저장" color="green" />
    </div>
  );
}
```

## Children Props

```jsx
function Card({ children }) {
  return (
    <div style={{ border: '1px solid #ddd', padding: '20px' }}>
      {children}
    </div>
  );
}

<Card>
  <h2>제목</h2>
  <p>내용</p>
</Card>
```

## Props 전달

문자열:
```jsx
<Component title="제목" />
```

숫자:
```jsx
<Component count={10} />
```

불린:
```jsx
<Component isActive={true} />
<Component isActive />
```

배열/객체:
```jsx
<Component items={['a', 'b', 'c']} />
<Component user={{ name: '홍길동', age: 25 }} />
```

함수:
```jsx
function Parent() {
  const handleClick = () => alert('클릭!');
  return <Child onClick={handleClick} />;
}

function Child({ onClick }) {
  return <button onClick={onClick}>버튼</button>;
}
```
