# 🚀 Mini Translator App

Ứng dụng dịch thuật tối giản, tự động dịch khi bạn bôi đen và nhấn Copy (Ctrl+C).

## ✨ Tính năng
- Tự động nhận diện ngôn ngữ gốc.
- Luôn nổi trên các cửa sổ khác (Always on top).
- Giao diện tối giản, dễ sử dụng.

## 🛠 Hướng dẫn cài đặt và sử dụng

### 1. Tải dự án về máy
```bash
git clone https://github.com
cd mini-translator
```

### 2. Cài đặt các công cụ hỗ trợ (Dành cho Linux/Ubuntu)
```bash
sudo apt update
sudo apt install python3-tk xclip xsel -y
```

### 3. Tạo môi trường ảo và cài thư viện
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Chạy ứng dụng
```bash
python3 view.py
```

## 📝 Lưu ý
- Đảm bảo bạn đã cài `python3-pip` trước khi chạy lệnh cài thư viện.
- Trên Linux, nếu gặp lỗi về Clipboard, hãy chắc chắn đã cài `xclip` hoặc `xsel`.
