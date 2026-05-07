import tkinter as tk
import threading
import re
import ctypes
from PIL import Image, ImageGrab
import requests
import time
import hashlib

class QuickTranslator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Quick Translator")
        self.window.geometry("800x350")
        self.window.configure(bg="#f5f5f7")
        self.window.minsize(600, 280)
        
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'Mozilla/5.0'})
        
        self.cache = {}
        
        self.setup_window_style()
        self.create_widgets()
        self.setup_always_on_top()
        self.setup_draggable()
        
        self.last_text = ""
        self.translate_timer = None
        self.is_screenshot_mode = False
        
    def setup_window_style(self):
        self.corner_radius = 16
        self.bg_color = "#f5f5f7"
        self.card_bg = "#ffffff"
        self.accent_color = "#007AFF"
        self.text_color = "#1c1c1e"
        self.secondary_text = "#8e8e93"
        
        self.window.attributes("-topmost", True)
        
        try:
            hwnd = ctypes.windll.dwmapi.DwmGetWindowAttribute(
                ctypes.windll.user32.GetParent(self.window.winfo_id()),
                20,
                ctypes.byref(ctypes.c_int(2)),
                4
            )
        except:
            pass
            
    def create_widgets(self):
        self.main_frame = tk.Frame(self.window, bg=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.title_bar = tk.Frame(self.main_frame, bg=self.bg_color, height=32)
        self.title_bar.pack(fill=tk.X, pady=(0, 6))
        self.title_bar.pack_propagate(False)
        
        self.title_label = tk.Label(
            self.title_bar,
            text="Quick Translator",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.title_label.pack(side=tk.LEFT, padx=6)
        
        self.btn_frame = tk.Frame(self.title_bar, bg=self.bg_color)
        self.btn_frame.pack(side=tk.RIGHT, padx=6)
        
        self.screenshot_btn = tk.Button(
            self.btn_frame,
            text="Screenshot",
            font=("Arial", 9),
            bg=self.accent_color,
            fg="white",
            activebackground="#0056b3",
            activeforeground="white",
            relief=tk.FLAT,
            padx=10,
            pady=3,
            cursor="hand2",
            command=self.start_screenshot_mode
        )
        self.screenshot_btn.pack(side=tk.LEFT, padx=(0, 6))
        
        self.close_btn = tk.Button(
            self.btn_frame,
            text="Close",
            font=("Arial", 9),
            bg="#ff3b30",
            fg="white",
            activebackground="#d63029",
            activeforeground="white",
            relief=tk.FLAT,
            padx=10,
            pady=3,
            cursor="hand2",
            command=self.window.quit
        )
        self.close_btn.pack(side=tk.LEFT)
        
        self.content_frame = tk.Frame(self.main_frame, bg=self.card_bg, highlightthickness=1, highlightbackground="#e0e0e0")
        self.content_frame.pack(fill=tk.BOTH, expand=True)
        
        self.paned = tk.PanedWindow(self.content_frame, orient=tk.HORIZONTAL, bg=self.card_bg, sashwidth=4, sashrelief=tk.FLAT, showhandle=False)
        self.paned.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)
        
        self.left_frame = tk.Frame(self.paned, bg=self.card_bg)
        self.paned.add(self.left_frame, width=380, minsize=200)
        
        self.left_label = tk.Label(
            self.left_frame,
            text="Input",
            font=("Arial", 10),
            bg=self.card_bg,
            fg=self.secondary_text
        )
        self.left_label.pack(anchor=tk.W, pady=(0, 2))
        
        self.input_text = tk.Text(
            self.left_frame,
            font=("Microsoft YaHei", 11),
            bg="#fafafa",
            fg=self.text_color,
            relief=tk.FLAT,
            wrap=tk.WORD,
            padx=10,
            pady=10,
            borderwidth=0,
            highlightthickness=1,
            highlightbackground="#e5e5ea",
            highlightcolor=self.accent_color
        )
        self.input_text.pack(fill=tk.BOTH, expand=True)
        self.input_text.bind("<KeyRelease>", self.on_text_change)
        
        self.right_frame = tk.Frame(self.paned, bg=self.card_bg)
        self.paned.add(self.right_frame, width=380, minsize=200)
        
        self.right_label = tk.Label(
            self.right_frame,
            text="Translation",
            font=("Arial", 10),
            bg=self.card_bg,
            fg=self.secondary_text
        )
        self.right_label.pack(anchor=tk.W, pady=(0, 2))
        
        self.output_text = tk.Text(
            self.right_frame,
            font=("Microsoft YaHei", 11),
            bg="#fafafa",
            fg=self.text_color,
            relief=tk.FLAT,
            wrap=tk.WORD,
            padx=10,
            pady=10,
            borderwidth=0,
            highlightthickness=1,
            highlightbackground="#e5e5ea",
            state=tk.DISABLED
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
    def setup_always_on_top(self):
        self.window.attributes("-topmost", True)
        
    def setup_draggable(self):
        self.drag_start_x = 0
        self.drag_start_y = 0
        
        self.title_bar.bind("<Button-1>", self.on_drag_start)
        self.title_bar.bind("<B1-Motion>", self.on_drag_motion)
        self.title_label.bind("<Button-1>", self.on_drag_start)
        self.title_label.bind("<B1-Motion>", self.on_drag_motion)
        
    def on_drag_start(self, event):
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        
    def on_drag_motion(self, event):
        x = self.window.winfo_x() + event.x - self.drag_start_x
        y = self.window.winfo_y() + event.y - self.drag_start_y
        self.window.geometry(f"+{x}+{y}")
        
    def is_chinese(self, text):
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', text)
        return len(chinese_chars) > len(text) * 0.3
        
    def translate_text(self, text):
        if not text.strip():
            return ""
        
        cache_key = hashlib.md5(text.encode()).hexdigest()
        if cache_key in self.cache:
            return self.cache[cache_key]
            
        if self.is_chinese(text):
            source_lang = 'zh'
            target_lang = 'en'
        else:
            source_lang = 'en'
            target_lang = 'zh-CN'
        
        result = self._translate_mymemory(text, source_lang, target_lang)
        if result:
            self.cache[cache_key] = result
            return result
        
        return "[Translation Error]"
    
    def _translate_mymemory(self, text, source_lang, target_lang):
        url = "https://api.mymemory.translated.net/get"
        params = {
            'q': text,
            'langpair': f'{source_lang}|{target_lang}'
        }
        try:
            response = self.session.get(url, params=params, timeout=3)
            if response.status_code == 200:
                result = response.json()
                if result.get('responseStatus') == 200:
                    return result['responseData']['translatedText']
        except:
            pass
        return None
            
    def on_text_change(self, event=None):
        if self.translate_timer:
            self.window.after_cancel(self.translate_timer)
            
        self.translate_timer = self.window.after(300, self.do_translate)
        
    def do_translate(self):
        current_text = self.input_text.get("1.0", tk.END).strip()
        
        if current_text == self.last_text:
            return
            
        self.last_text = current_text
        
        if not current_text:
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.config(state=tk.DISABLED)
            return
            
        def translate_thread():
            result = self.translate_text(current_text)
            self.window.after(0, lambda: self.update_output(result))
            
        threading.Thread(target=translate_thread, daemon=True).start()
        
    def update_output(self, text):
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.config(state=tk.DISABLED)
        
    def start_screenshot_mode(self):
        self.window.withdraw()
        self.is_screenshot_mode = True
        
        self.screenshot_window = tk.Toplevel()
        self.screenshot_window.attributes("-fullscreen", True)
        self.screenshot_window.attributes("-topmost", True)
        self.screenshot_window.configure(bg="black", cursor="cross")
        self.screenshot_window.attributes("-alpha", 0.3)
        
        self.screenshot_canvas = tk.Canvas(
            self.screenshot_window,
            bg="black",
            highlightthickness=0
        )
        self.screenshot_canvas.pack(fill=tk.BOTH, expand=True)
        
        self.start_x = None
        self.start_y = None
        self.rect_id = None
        
        self.screenshot_canvas.bind("<Button-1>", self.on_screenshot_start)
        self.screenshot_canvas.bind("<B1-Motion>", self.on_screenshot_drag)
        self.screenshot_canvas.bind("<ButtonRelease-1>", self.on_screenshot_end)
        self.screenshot_canvas.bind("<Escape>", self.cancel_screenshot)
        
    def on_screenshot_start(self, event):
        self.start_x = event.x
        self.start_y = event.y
        
    def on_screenshot_drag(self, event):
        if self.rect_id:
            self.screenshot_canvas.delete(self.rect_id)
        self.rect_id = self.screenshot_canvas.create_rectangle(
            self.start_x, self.start_y, event.x, event.y,
            outline="#007AFF", width=2, fill=""
        )
        
    def on_screenshot_end(self, event):
        if self.start_x is None or self.start_y is None:
            return
            
        x1 = min(self.start_x, event.x)
        y1 = min(self.start_y, event.y)
        x2 = max(self.start_x, event.x)
        y2 = max(self.start_y, event.y)
        
        self.screenshot_window.destroy()
        
        try:
            time.sleep(0.1)
            screenshot = ImageGrab.grab(bbox=(x1, y1, x2, y2))
            text = self.ocr_image(screenshot)
            
            if text:
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", text)
                self.do_translate()
        except Exception as e:
            print(f"Screenshot error: {e}")
            
        self.window.deiconify()
        self.is_screenshot_mode = False
        
    def cancel_screenshot(self, event=None):
        self.screenshot_window.destroy()
        self.window.deiconify()
        self.is_screenshot_mode = False
        
    def ocr_image(self, image):
        try:
            import pytesseract
            text = pytesseract.image_to_string(image, lang='chi_sim+eng')
            return text.strip()
        except ImportError:
            return "[OCR Error: Please install pytesseract and Tesseract OCR]"
        except Exception as e:
            return f"[OCR Error: {str(e)}]"
            
    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    app = QuickTranslator()
    app.run()
