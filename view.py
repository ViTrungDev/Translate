import os
from tkinter import *
from tkinter import ttk  
from define import *
import main # Import file logic
from PIL import Image, ImageTk

# Khởi tạo cửa sổ chính
root = Tk()
root.title("Mini Translator")

icon_path = os.path.join(os.path.dirname(__file__), 'image', 'translate.png')
print(f"--- Đang tìm logo tại: {icon_path}")

if os.path.exists(icon_path):
    img = Image.open(icon_path)
    img = img.resize((32, 32)) 
    photo = ImageTk.PhotoImage(img)
    root.iconphoto(False, photo)
    root.icon = photo 
else:
    print("❌ Không tìm thấy logo, sử dụng icon mặc định.")

# Thiết lập kích thước từ file define
try:
    root.geometry(f"{WINDOWS_WIDTH}x{WINDOWS_HEIGHT}+{WINDOWS_WIDTH_TOP}+{WINDOWS_HEIGHT_LEFT}")
except:
    root.geometry("500x350+500+200")

root.attributes('-topmost', True)
root.resizable(False, False)

# --- GIAO DIỆN ---
header_frame = Frame(root)
header_frame.pack(pady=10, fill=X)

Label(header_frame, text="Auto Detect", font=("Arial", 10, "italic"), fg="gray").pack(side=LEFT, padx=20)
Label(header_frame, text="➜").pack(side=LEFT, padx=10)

lang_target = StringVar()
style = ttk.Style()
style.map('TCombobox', fieldbackground=[('readonly', '#ffffff')]) # Màu nền ô nhập
style.map('TCombobox', background=[('readonly', '#ffffff')])      # Màu nền nút mũi tên

# Khi tạo Combobox, không dùng bg nữa
combo_lang = ttk.Combobox(header_frame, textvariable=lang_target, width=15, state="readonly")
combo_lang['values'] = ('Vietnamese', 'English', 'Japanese', 'Korean', 'French', 'German', 'Spanish', 'Chinese')
combo_lang.current(0)
combo_lang.pack(side=LEFT, padx=10)

content_frame = Frame(root)
content_frame.pack(expand=True, fill=BOTH, padx=10, pady=10)

original_box = Label(content_frame, text="Bôi đen & Copy chữ bất kỳ...", wraplength=200, 
                     bg="#f9f9f9", relief="groove", height=10, width=20, anchor="nw", justify="left", padx=10, pady=10)
original_box.pack(side=LEFT, expand=True, fill=BOTH, padx=5)

translated_box = Label(content_frame, text="Bản dịch sẽ hiện ở đây...", wraplength=200, 
                       bg="#e8f0fe", relief="groove", height=10, width=20, fg="blue", anchor="nw", justify="left", padx=10, pady=10)
translated_box.pack(side=LEFT, expand=True, fill=BOTH, padx=5)

status = Label(root, text="Đang khởi động...", bd=1, relief=SUNKEN, anchor=W)
status.pack(side=BOTTOM, fill=X)

# --- KẾT NỐI LOGIC ---
# Gom các widget vào dictionary để file main dễ sử dụng
ui_elements = {
    'original_box': original_box,
    'translated_box': translated_box,
    'status': status,
    'lang_target': lang_target
}

def app_loop():
    # Gọi hàm xử lý từ file main
    main.check_and_translate(ui_elements)
    # Lặp lại sau 1 giây
    root.after(1000, app_loop)

# Bắt đầu vòng lặp kiểm tra
status.config(text="Sẵn sàng - Hãy thử Copy một đoạn văn")
app_loop()

root.mainloop()
