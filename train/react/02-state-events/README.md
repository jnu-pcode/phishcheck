# 02. State & Events

useState로 상태 관리, 이벤트 처리

## State

컴포넌트 안에서 변할 수 있는 데이터

## useState

```jsx
import { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>카운트: {count}</p>
      <button onClick={() => setCount(count + 1)}>증가</button>
    </div>
  );
}
```

동작:
1. `useState(0)` - 초기값 0
2. `count` - 현재 값
3. `setCount` - 변경 함수
4. `setCount(count + 1)` - 상태 업데이트
5. 자동 재렌더링

## 이벤트

onClick:
```jsx
<button onClick={() => alert('클릭!')}>버튼</button>
```

onChange:
```jsx
<input
  type="text"
  value={text}
  onChange={(e) => setText(e.target.value)}
/>
```

onSubmit:
```jsx
<form onSubmit={(e) => {
  e.preventDefault();
  console.log('제출!');
}}>
  <button type="submit">전송</button>
</form>
```

## useState 패턴

숫자:
```jsx
const [count, setCount] = useState(0);
setCount(count + 1);
```

문자열:
```jsx
const [name, setName] = useState('');
<input value={name} onChange={(e) => setName(e.target.value)} />
```

불린:
```jsx
const [isOpen, setIsOpen] = useState(false);
setIsOpen(!isOpen);
```

배열:
```jsx
const [items, setItems] = useState([]);
setItems([...items, newItem]);
```

## 이벤트 객체

```jsx
<input onChange={(e) => {
  console.log(e.target.value);  // 입력값
  console.log(e.target.name);   // name
}} />
```

자주 쓰는 속성:
- `e.target.value`
- `e.target.checked`
- `e.preventDefault()`
