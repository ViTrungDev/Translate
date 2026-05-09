import pyperclip
from googletrans import Translator

# Khởi tạo công cụ dịch
translator = Translator()
last_text = ""

def check_and_translate(ui):
    global last_text
    try:
        # 1. Lấy text từ Clipboard
        current_text = pyperclip.paste().strip()

        # 2. Kiểm tra nếu có text mới và không trùng với lần trước
        if current_text and current_text != last_text:
            print(f"-> Phát hiện text mới: {current_text}")
            last_text = current_text
            
            # Cập nhật trạng thái tạm thời trên giao diện
            ui['original_box'].config(text=current_text)
            ui['translated_box'].config(text="Đang dịch...", fg="orange")
            
            # Xác định ngôn ngữ đích từ Combobox
            target_map = {
                'Vietnamese': 'vi', 'English': 'en', 'Japanese': 'ja', 
                'Korean': 'ko', 'French': 'fr', 'German': 'de', 
                'Spanish': 'es', 'Chinese': 'zh-cn'
            }
            selected_lang = ui['lang_target'].get()
            dest_lang = target_map.get(selected_lang, 'vi')

            # 3. Gọi API dịch
            result = translator.translate(current_text, dest=dest_lang)
            
            # 4. Hiển thị kết quả lên giao diện
            ui['translated_box'].config(text=result.text, fg="blue")
            ui['status'].config(text=f"Trạng thái: Đã dịch ({result.src} -> {dest_lang})")
            print(f"-> Kết quả: {result.text}")

    except Exception as e:
        print(f"❌ Lỗi logic: {e}")
        ui['status'].config(text=f"Lỗi: {e}")
