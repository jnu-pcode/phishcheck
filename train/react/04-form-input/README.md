# 04. Form & Input

폼 데이터 수집, 여러 입력 필드 관리, 유효성 검사

## 제어 컴포넌트

React 상태로 입력 값 관리

```jsx
const [value, setValue] = useState('');

<input
  value={value}
  onChange={(e) => setValue(e.target.value)}
/>
```

## 여러 입력 필드

객체 상태:
```jsx
const [form, setForm] = useState({
  email: '',
  password: ''
});

const handleChange = (e) => {
  setForm({
    ...form,
    [e.target.name]: e.target.value
  });
};
```

## 폼 제출

```jsx
const handleSubmit = (e) => {
  e.preventDefault();
  console.log(form);
};

<form onSubmit={handleSubmit}>
  <input ... />
  <button type="submit">제출</button>
</form>
```

## 입력 타입

textarea:
```jsx
<textarea
  value={text}
  onChange={(e) => setText(e.target.value)}
  rows="4"
/>
```

checkbox:
```jsx
<input
  type="checkbox"
  checked={isChecked}
  onChange={(e) => setIsChecked(e.target.checked)}
/>
```

select:
```jsx
<select value={selected} onChange={(e) => setSelected(e.target.value)}>
  <option value="a">옵션 A</option>
  <option value="b">옵션 B</option>
</select>
```

## 유효성 검사

제출 시 검사:
```jsx
const handleSubmit = (e) => {
  e.preventDefault();

  if (!email.includes('@')) {
    alert('이메일을 확인하세요');
    return;
  }
};
```

필수 필드:
```jsx
const errors = [];

if (!form.email) errors.push('이메일 필수');
if (!form.body) errors.push('본문 필수');

if (errors.length > 0) {
  alert(errors.join('\n'));
  return;
}
```

## name 속성 활용

```jsx
<input name="email" value={form.email} onChange={handleChange} />
<input name="password" value={form.password} onChange={handleChange} />

const handleChange = (e) => {
  setForm({
    ...form,
    [e.target.name]: e.target.value
  });
};
```
