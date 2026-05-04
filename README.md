# Todo App (FastAPI + Firebase)

## 1. Giới thiệu

Đây là ứng dụng Todo đơn giản cho phép người dùng:

* Đăng nhập bằng Firebase Authentication
* Thêm công việc (task)
* Xem danh sách công việc theo từng user

Dữ liệu được lưu trên Firebase Firestore, backend sử dụng FastAPI để cung cấp API.

---

## 2. Cài đặt environment

### Yêu cầu

* Python 3.10 trở lên
* pip
* Trình duyệt web

---

### Cài đặt backend

Mở PowerShell:

```powershell
cd backend
python -m venv venv
```

Kích hoạt môi trường ảo:

```powershell
.\venv\Scripts\Activate
```

Nếu bị lỗi quyền, chạy:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Sau đó kích hoạt lại:

```powershell
.\venv\Scripts\Activate
```

Cài thư viện:

```powershell
pip install -r requirements.txt
```

---

### Firebase setup

* Tạo project trên Firebase
* Bật Authentication (Email/Password)
* Tạo Firestore Database (Test mode)
* Tải file serviceAccountKey.json
* Đặt vào thư mục:

```text
backend/serviceAccountKey.json
```

---

## 3. Chạy backend

Mở PowerShell:

```powershell
cd backend
.\venv\Scripts\Activate
uvicorn main:app --reload
```

Nếu chạy thành công sẽ thấy:

```text
Uvicorn running on http://127.0.0.1:8000
```

Có thể test API tại:

```text
http://127.0.0.1:8000/docs
```

---

## 4. Chạy frontend

Mở PowerShell:

```powershell
cd frontend
python -m http.server 5500
```

Mở trình duyệt:

```text
http://127.0.0.1:5500
```

---

## 5. Cấu hình Firebase frontend

Trong file index.html, tìm:

```js
const firebaseConfig = { ... }
```

Dán cấu hình Firebase của bạn vào đây.

---

## 6. Cách sử dụng

1. Nhấn Login
2. Nhập email và password
3. Nhập nội dung task
4. Nhấn Add
5. Task sẽ hiển thị bên dưới

---

## 7. Cấu trúc thư mục

```text
lab2-api-firebase/
│
├── backend/
│   ├── main.py
│   ├── serviceAccountKey.json
│   └── venv/
│
├── frontend/
│   └── index.html
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 8. Video demo

Link video demo:

```text
https://drive.google.com/file/d/1Mkj6my9A2lXsJpgjM8ESvBRNW05eigrS/view?usp=sharing
```

---

## 9. Kết luận

Ứng dụng đã hoàn thành các chức năng:

* Đăng nhập bằng Firebase
* Thêm và lấy task từ Firestore
* Phân tách frontend và backend rõ ràng

---
