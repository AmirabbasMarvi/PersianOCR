import pytesseract
from PIL import Image
import cv2
import arabic_reshaper
from bidi.algorithm import get_display
import tkinter as tk
from tkinter import filedialog, scrolledtext, font

# --- پیش‌پردازش تصویر ---
def preprocess(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    processed_path = "preprocessed.png"
    cv2.imwrite(processed_path, thresh)
    return processed_path

# --- اجرای OCR ---
def image_to_string(image_path, lang="fas+eng"):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang=lang)
    reshaped_text = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped_text)
    return bidi_text

# --- انتخاب تصویر و نمایش متن ---
def open_image():
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp")])
    if file_path:
        processed = preprocess(file_path)
        text = image_to_string(processed)
        text_box.config(state="normal")
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END, text)
        text_box.config(state="disabled")
        with open("output.txt", "w", encoding="utf-8") as f:
            f.write(text)

# --- رابط گرافیکی ---
root = tk.Tk()
root.title("OCR فارسی و انگلیسی")

# فونت فارسی مناسب
persian_font = font.Font(family="Tahoma", size=12)

# دکمه با متن انگلیسی
btn_open = tk.Button(root, text="Select Image", command=open_image, font=("Arial", 12))
btn_open.pack(pady=10)

# TextBox برای نمایش متن فارسی
text_box = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=60,
    height=20,
    font=persian_font,
    undo=True,
    spacing3=2,
    padx=5,
    pady=5,
)
text_box.pack(padx=10, pady=10)
text_box.tag_configure("right", justify="right")
text_box.insert(tk.END, "")
text_box.tag_add("right", "1.0", "end")
text_box.config(state="disabled")

root.mainloop()
