# gui.py
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import json
import os
from core import mask_data, unmask_data, generate_mask, detect_sensitive_data
from utils import read_file, write_file, load_keywords, add_keyword, remove_keyword


class AnonymizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔒 Công Cụ Che Giấu Dữ Liệu")
        self.root.geometry("1200x750")
        self.root.resizable(True, True)

        # Biến trạng thái
        self.current_mapping = {}
        self.mapping_path = None
        self.mask_file_path = None
        self.manual_mark_list = []
        self.current_frame = None
        self.bg_color = "#1e1e1e"
        self.fg_color = "#ffffff"
        self.current_file_name = None
        self.keyword_list = []
        self.language = "vi"
        self.strings = self.get_strings()

        self.setup_styles()
        self.show_home()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

    def clear_frame(self):
        if self.current_frame:
            for widget in self.current_frame.winfo_children():
                widget.destroy()
            self.current_frame.destroy()
            self.current_frame = None

    # ==================== NGÔN NGỮ ====================
    def get_strings(self):
        return {
            'vi': {
                'title': "🔒 Công Cụ Che Giấu Dữ Liệu",
                'subtitle': "Bảo vệ thông tin nhạy cảm trước khi gửi cho AI",
                'home': "TRANG CHỦ",
                'help': "📖 Hướng dẫn",
                'mask': "🔐 Che giấu",
                'unmask': "🔓 Giải mã",
                'theme': "🎨 Đổi màu",
                'exit': "🚪 Thoát",
                'language': "🌐 Ngôn ngữ",
                'back': "⬅ Quay lại",
                'mask_from_file': "📄 Che giấu từ tập tin",
                'mask_from_text': "📝 Che giấu từ văn bản",
                'insert_file': "1. Chèn tập tin:",
                'no_file': "Chưa chọn tập tin",
                'choose_file': "📂 Chọn tập tin",
                'mark_keyword': "2. Đánh dấu từ khóa:",
                'mark_btn': "📌 Đánh dấu từ khóa đã bôi đen",
                'auto_detect': "🔍 Tự động phát hiện",
                'keyword_list': "3. Danh sách từ cần che:",
                'add': "➕ Thêm",
                'edit': "✏️ Sửa",
                'delete': "❌ Xóa",
                'preview_export': "4. Xem trước và xuất tập tin:",
                'preview_btn': "👁️ Xem trước",
                'export_btn': "💾 Xuất tập tin",
                'choose_type': "Chọn hình thức che giấu:",
                'unmask_from_file': "📄 Giải mã từ tập tin",
                'unmask_from_text': "📝 Giải mã từ văn bản",
                'file_mask': "Tập tin đã che giấu (.txt):",
                'file_key': "Tập tin khóa (.json):",
                'unmask_btn': "🔓 GIẢI MÃ",
                'save_result': "💾 Lưu kết quả",
                'result': "Kết quả giải mã:",
                'enter_text': "Nhập nội dung của bạn tại đây...",
                'enter_mask': "Nhập nội dung đã được che giấu tại đây...",
                'key_hint': '💡 Định dạng: {"giá_trị_gốc": "#mã_che", "admin": "#X9kL2m"}',
                'key_placeholder': '{\n    "admin": "#X9kL2m",\n    "password": "#P3qR7s"\n}',
                'unmask_text_btn': "🔓 GIẢI MÃ",
                'choose_unmask_type': "Chọn hình thức giải mã:",
                'help_title': "📖 HƯỚNG DẪN SỬ DỤNG",
                'footer': "© 2024 - Công cụ che giấu dữ liệu | Phiên bản 1.0",
                'warning_no_data': "⚠️ Không có dữ liệu để xem trước!",
                'warning_select_keyword': "⚠️ Vui lòng bôi đen từ khóa cần đánh dấu!",
                'warning_no_keyword': "⚠️ Vui lòng chọn từ khóa cần xóa!",
                'warning_no_file': "⚠️ Không có dữ liệu để lưu!",
                'warning_preview_first': "⚠️ Vui lòng xem trước trước khi xuất tập tin!",
                'warning_choose_key': "⚠️ Vui lòng chọn tập tin khóa!",
                'warning_choose_mask': "⚠️ Vui lòng nhập hoặc mở tập tin đã che giấu!",
                'warning_enter_mask': "⚠️ Vui lòng nhập nội dung đã che giấu!",
                'warning_enter_key': "⚠️ Vui lòng nhập khóa!",
                'success_found': "✅ Đã tìm thấy {0} từ khóa cần che!",
                'success_auto_detect': "✅ Đã phát hiện {0} dữ liệu nhạy cảm!",
                'success_saved': "✅ Đã lưu:\n📄 {0}\n📄 {1}",
                'success_unmask': "✅ Đã giải mã {0} giá trị!",
                'success_saved_file': "✅ Đã lưu tập tin:\n{0}",
                'error_key_invalid': "Lỗi: Khóa không đúng định dạng JSON!",
                'theme_changed': "🎨 Đã chuyển sang chế độ {0}!",
                'dark': 'Tối',
                'light': 'Sáng',
                'confirm_exit': "Bạn có chắc muốn thoát?",
            },
            'en': {
                'title': "🔒 Data Masking Tool",
                'subtitle': "Protect sensitive information before sending to AI",
                'home': "HOME",
                'help': "📖 Help",
                'mask': "🔐 Mask",
                'unmask': "🔓 Unmask",
                'theme': "🎨 Theme",
                'exit': "🚪 Exit",
                'language': "🌐 Language",
                'back': "⬅ Back",
                'mask_from_file': "📄 Mask from file",
                'mask_from_text': "📝 Mask from text",
                'insert_file': "1. Insert file:",
                'no_file': "No file selected",
                'choose_file': "📂 Choose file",
                'mark_keyword': "2. Mark keyword:",
                'mark_btn': "📌 Mark selected keyword",
                'auto_detect': "🔍 Auto-detect",
                'keyword_list': "3. Keywords to mask:",
                'add': "➕ Add",
                'edit': "✏️ Edit",
                'delete': "❌ Delete",
                'preview_export': "4. Preview and export:",
                'preview_btn': "👁️ Preview",
                'export_btn': "💾 Export",
                'choose_type': "Choose masking method:",
                'unmask_from_file': "📄 Unmask from file",
                'unmask_from_text': "📝 Unmask from text",
                'file_mask': "Masked file (.txt):",
                'file_key': "Key file (.json):",
                'unmask_btn': "🔓 UNMASK",
                'save_result': "💾 Save result",
                'result': "Decrypted result:",
                'enter_text': "Enter your content here...",
                'enter_mask': "Enter masked content here...",
                'key_hint': '💡 Format: {"original_value": "#mask_code", "admin": "#X9kL2m"}',
                'key_placeholder': '{\n    "admin": "#X9kL2m",\n    "password": "#P3qR7s"\n}',
                'unmask_text_btn': "🔓 UNMASK",
                'choose_unmask_type': "Choose unmasking method:",
                'help_title': "📖 USER GUIDE",
                'footer': "© 2024 - Data Masking Tool | Version 1.0",
                'warning_no_data': "⚠️ No data to preview!",
                'warning_select_keyword': "⚠️ Please highlight the keyword to mark!",
                'warning_no_keyword': "⚠️ Please select a keyword to delete!",
                'warning_no_file': "⚠️ No data to save!",
                'warning_preview_first': "⚠️ Please preview before exporting!",
                'warning_choose_key': "⚠️ Please select a key file!",
                'warning_choose_mask': "⚠️ Please enter or open a masked file!",
                'warning_enter_mask': "⚠️ Please enter masked content!",
                'warning_enter_key': "⚠️ Please enter the key!",
                'success_found': "✅ Found {0} keywords to mask!",
                'success_auto_detect': "✅ Detected {0} sensitive data!",
                'success_saved': "✅ Saved:\n📄 {0}\n📄 {1}",
                'success_unmask': "✅ Successfully decrypted {0} values!",
                'success_saved_file': "✅ Saved file:\n{0}",
                'error_key_invalid': "Error: Invalid JSON key format!",
                'theme_changed': "🎨 Switched to {0} Mode!",
                'dark': 'Dark',
                'light': 'Light',
                'confirm_exit': "Are you sure you want to exit?",
            }
        }

    def tr(self, key):
        return self.strings[self.language].get(key, key)

    def toggle_language(self):
        self.language = "en" if self.language == "vi" else "vi"
        self.root.title(self.tr('title'))
        self.show_home()

    # ==================== TRANG CHỦ ====================
    def show_home(self):
        self.clear_frame()

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        title = tk.Label(
            self.current_frame,
            text=self.tr('title'),
            font=('Arial', 32, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        )
        title.pack(pady=40)

        sub = tk.Label(
            self.current_frame,
            text=self.tr('subtitle'),
            font=('Arial', 14),
            fg=self.fg_color,
            bg=self.bg_color
        )
        sub.pack(pady=5)

        tk.Frame(self.current_frame, height=2, bg='#444444').pack(fill='x', pady=30, padx=100)

        btn_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        btn_frame.pack(pady=20)

        buttons = [
            (self.tr('help'), self.show_help, "#2196F3"),
            (self.tr('mask'), self.show_mask_menu, "#4CAF50"),
            (self.tr('unmask'), self.show_unmask_menu, "#FF9800"),
            (self.tr('language'), self.toggle_language, "#9C27B0"),
            (self.tr('theme'), self.toggle_theme, "#607D8B"),
            (self.tr('exit'), self.exit_app, "#f44336"),
        ]

        for i, (text, command, color) in enumerate(buttons):
            btn = tk.Button(
                btn_frame,
                text=text,
                font=('Arial', 14),
                width=25,
                height=1,
                bg=color,
                fg='white',
                relief='raised',
                bd=3,
                cursor='hand2',
                command=command,
                anchor='center'
            )
            btn.grid(row=i, column=0, padx=10, pady=6, sticky='w')

        footer = tk.Label(
            self.current_frame,
            text=self.tr('footer'),
            font=('Arial', 9),
            fg='#888888',
            bg=self.bg_color
        )
        footer.pack(side='bottom', pady=20)

    # ==================== HƯỚNG DẪN ====================
    def show_help(self):
        self.clear_frame()

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_home,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('help_title'),
            font=('Arial', 20, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        text_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        text_frame.pack(fill='both', expand=True, padx=40, pady=10)

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side='right', fill='y')

        text_widget = tk.Text(
            text_frame,
            font=('Consolas', 10),
            bg='#2d2d2d',
            fg='#00ff00',
            wrap=tk.WORD,
            relief='flat',
            padx=20,
            pady=20,
            yscrollcommand=scrollbar.set
        )
        text_widget.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=text_widget.yview)

        if self.language == 'vi':
            help_text = """
    ╔═══════════════════════════════════════════════════════════════╗
    ║                     HƯỚNG DẪN SỬ DỤNG                        ║
    ╚═══════════════════════════════════════════════════════════════╝

    🔐 1. CHE GIẤU DỮ LIỆU (MASK)
    ───────────────────────────────────────────────────────────────
       • Chọn "Che giấu" → Chọn "Che giấu từ tập tin" hoặc "Che giấu từ văn bản"

       • Che giấu từ tập tin:
         - Chèn tập tin → Chọn tập tin .txt cần che
         - Tự động phát hiện → Tool tự tìm Email, SĐT, CCCD...
         - Đánh dấu thủ công → Bôi đen và ấn "Đánh dấu"
         - Xem danh sách từ cần che (có thể thêm/sửa/xóa)
         - Xem trước → Xem kết quả
         - Xuất tập tin → Lưu 2 tập tin: _mask.txt và _key.json

    🔓 2. GIẢI MÃ DỮ LIỆU (UNMASK)
    ───────────────────────────────────────────────────────────────
       • Chọn "Giải mã" → Chọn "Giải mã từ tập tin" hoặc "Giải mã từ văn bản"

       • Giải mã từ tập tin:
         - Chọn tập tin đã che giấu (.txt)
         - Chọn tập tin khóa (.json)
         - Bấm giải mã → Kết quả hiển thị

    💾 3. TÊN TẬP TIN TỰ ĐỘNG
    ───────────────────────────────────────────────────────────────
       • abc.txt → abc_mask.txt + abc_key.json
       • Nhập tay → custom_mask.txt + custom_key.json

    ⚠️ 4. LƯU Ý QUAN TRỌNG
    ───────────────────────────────────────────────────────────────
       • KHÔNG gửi tập tin khóa cho AI!
       • Giữ tập tin khóa an toàn để giải mã sau
       • Nếu mất khóa → Không thể khôi phục dữ liệu

    📌 5. CÁC LOẠI DỮ LIỆU TỰ ĐỘNG PHÁT HIỆN
    ───────────────────────────────────────────────────────────────
       • Email: user@gmail.com
       • Số điện thoại: 0987654321
       • CCCD/CMND: 012345678901
       • Ngày sinh: 15/07/1990
       • Số tài khoản: 1234567890123456
            """
        else:
            help_text = """
    ╔═══════════════════════════════════════════════════════════════╗
    ║                     USER GUIDE                               ║
    ╚═══════════════════════════════════════════════════════════════╝

    🔐 1. MASK DATA
    ───────────────────────────────────────────────────────────────
       • Select "Mask" → Choose "Mask from file" or "Mask from text"

       • Mask from file:
         - Insert file → Select .txt file to mask
         - Auto-detect → Tool finds Email, Phone, ID...
         - Manual mark → Highlight and click "Mark"
         - View keyword list (add/edit/delete)
         - Preview → See the result
         - Export → Save 2 files: _mask.txt and _key.json

    🔓 2. UNMASK DATA
    ───────────────────────────────────────────────────────────────
       • Select "Unmask" → Choose "Unmask from file" or "Unmask from text"

       • Unmask from file:
         - Select masked file (.txt)
         - Select key file (.json)
         - Click unmask → Result displayed

    💾 3. AUTO FILE NAMING
    ───────────────────────────────────────────────────────────────
       • abc.txt → abc_mask.txt + abc_key.json
       • Manual input → custom_mask.txt + custom_key.json

    ⚠️ 4. IMPORTANT NOTES
    ───────────────────────────────────────────────────────────────
       • DO NOT send key file to AI!
       • Keep key file safe for decryption
       • Losing key → Cannot recover original data

    📌 5. AUTO-DETECTED DATA TYPES
    ───────────────────────────────────────────────────────────────
       • Email: user@gmail.com
       • Phone: 0987654321
       • ID: 012345678901
       • Birthday: 15/07/1990
       • Account: 1234567890123456
            """

        text_widget.insert('1.0', help_text)
        text_widget.config(state='disabled')

    # ==================== MENU MASK ====================
    def show_mask_menu(self):
        self.clear_frame()

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_home,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('mask'),
            font=('Arial', 20, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        menu_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        menu_frame.pack(expand=True)

        tk.Label(
            menu_frame,
            text=self.tr('choose_type'),
            font=('Arial', 16),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(pady=20)

        btn_frame = tk.Frame(menu_frame, bg=self.bg_color)
        btn_frame.pack()

        tk.Button(
            btn_frame,
            text=self.tr('mask_from_file'),
            font=('Arial', 14),
            width=25,
            height=2,
            bg='#4CAF50',
            fg='white',
            command=self.show_mask_file,
            cursor='hand2'
        ).pack(side='left', padx=20)

        tk.Button(
            btn_frame,
            text=self.tr('mask_from_text'),
            font=('Arial', 14),
            width=25,
            height=2,
            bg='#2196F3',
            fg='white',
            command=self.show_mask_text,
            cursor='hand2'
        ).pack(side='left', padx=20)

    # ==================== MASK TỪ FILE ====================
    def show_mask_file(self):
        self.clear_frame()
        self.keyword_list = []

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_mask_menu,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('mask_from_file'),
            font=('Arial', 18, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        main_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Row 1: Insert file
        row1 = tk.Frame(main_frame, bg=self.bg_color)
        row1.pack(fill='x', pady=5)

        tk.Label(row1, text=self.tr('insert_file'), font=('Arial', 12, 'bold'), fg=self.fg_color, bg=self.bg_color).pack(
            side='left', padx=5)
        self.file_label = tk.Label(row1, text=self.tr('no_file'), font=('Arial', 10), fg='#ff9800', bg=self.bg_color)
        self.file_label.pack(side='left', padx=10)
        tk.Button(row1, text=self.tr('choose_file'), font=('Arial', 10), bg='#2196F3', fg='white',
                  command=self.load_file_for_mask, cursor='hand2').pack(side='left', padx=5)

        # Row 2: Đánh dấu từ khóa + Auto Detect
        row2 = tk.Frame(main_frame, bg=self.bg_color)
        row2.pack(fill='both', expand=True, pady=5)

        tk.Label(row2, text=self.tr('mark_keyword'), font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        self.input_text = scrolledtext.ScrolledText(row2, height=6, wrap=tk.WORD, font=('Consolas', 10), bg='#2d2d2d',
                                                    fg='#00ff00', insertbackground='white')
        self.input_text.pack(fill='both', expand=True, pady=5)

        btn_frame2 = tk.Frame(row2, bg=self.bg_color)
        btn_frame2.pack(fill='x', pady=5)

        tk.Button(btn_frame2, text=self.tr('mark_btn'), font=('Arial', 10), bg='#FF9800', fg='white',
                  command=self.mark_keyword_from_text, cursor='hand2').pack(side='left', padx=5)

        tk.Button(btn_frame2, text=self.tr('auto_detect'), font=('Arial', 10), bg='#2196F3', fg='white',
                  command=self.auto_detect_keywords, cursor='hand2').pack(side='left', padx=5)

        # Row 3: Danh sách từ cần che
        row3 = tk.Frame(main_frame, bg=self.bg_color)
        row3.pack(fill='both', expand=True, pady=5)

        tk.Label(row3, text=self.tr('keyword_list'), font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        list_frame = tk.Frame(row3, bg=self.bg_color)
        list_frame.pack(fill='both', expand=True, pady=5)

        self.keyword_listbox = tk.Listbox(list_frame, font=('Consolas', 10), bg='#2d2d2d', fg='#00ff00', height=4)
        self.keyword_listbox.pack(side='left', fill='both', expand=True)

        list_btn_frame = tk.Frame(list_frame, bg=self.bg_color)
        list_btn_frame.pack(side='right', fill='y', padx=5)

        tk.Button(list_btn_frame, text=self.tr('add'), font=('Arial', 9), bg='#4CAF50', fg='white',
                  command=self.add_keyword_manual, cursor='hand2').pack(pady=2)
        tk.Button(list_btn_frame, text=self.tr('edit'), font=('Arial', 9), bg='#FF9800', fg='white',
                  command=self.edit_keyword_manual, cursor='hand2').pack(pady=2)
        tk.Button(list_btn_frame, text=self.tr('delete'), font=('Arial', 9), bg='#f44336', fg='white',
                  command=self.delete_keyword_manual, cursor='hand2').pack(pady=2)

        # Row 4: Preview và Export
        row4 = tk.Frame(main_frame, bg=self.bg_color)
        row4.pack(fill='both', expand=True, pady=5)

        tk.Label(row4, text=self.tr('preview_export'), font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        self.preview_text = scrolledtext.ScrolledText(row4, height=5, wrap=tk.WORD, font=('Consolas', 10), bg='#2d2d2d',
                                                      fg='#00ff00', insertbackground='white')
        self.preview_text.pack(fill='both', expand=True, pady=5)

        action_frame = tk.Frame(row4, bg=self.bg_color)
        action_frame.pack(fill='x', pady=5)
        tk.Button(action_frame, text=self.tr('preview_btn'), font=('Arial', 10), bg='#2196F3', fg='white',
                  command=self.preview_mask, cursor='hand2').pack(side='left', padx=5)
        tk.Button(action_frame, text=self.tr('export_btn'), font=('Arial', 10), bg='#4CAF50', fg='white',
                  command=self.export_mask_result, cursor='hand2').pack(side='left', padx=5)

    # ==================== MASK TỪ VĂN BẢN ====================
    def show_mask_text(self):
        self.clear_frame()
        self.keyword_list = []

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_mask_menu,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('mask_from_text'),
            font=('Arial', 18, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        main_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        tk.Label(main_frame, text="Nhập văn bản cần che giấu:", font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        self.input_text = scrolledtext.ScrolledText(main_frame, height=6, wrap=tk.WORD, font=('Consolas', 10),
                                                    bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.input_text.pack(fill='both', expand=True, pady=5)
        self.input_text.insert('1.0', self.tr('enter_text'))

        btn_frame = tk.Frame(main_frame, bg=self.bg_color)
        btn_frame.pack(fill='x', pady=5)

        tk.Button(btn_frame, text=self.tr('mark_btn'), font=('Arial', 10), bg='#FF9800', fg='white',
                  command=self.mark_keyword_from_text, cursor='hand2').pack(side='left', padx=5)

        tk.Button(btn_frame, text=self.tr('auto_detect'), font=('Arial', 10), bg='#2196F3', fg='white',
                  command=self.auto_detect_keywords, cursor='hand2').pack(side='left', padx=5)

        # Danh sách từ cần che
        tk.Label(main_frame, text=self.tr('keyword_list'), font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        list_frame = tk.Frame(main_frame, bg=self.bg_color)
        list_frame.pack(fill='both', expand=True, pady=5)

        self.keyword_listbox = tk.Listbox(list_frame, font=('Consolas', 10), bg='#2d2d2d', fg='#00ff00', height=4)
        self.keyword_listbox.pack(side='left', fill='both', expand=True)

        list_btn_frame = tk.Frame(list_frame, bg=self.bg_color)
        list_btn_frame.pack(side='right', fill='y', padx=5)

        tk.Button(list_btn_frame, text=self.tr('add'), font=('Arial', 9), bg='#4CAF50', fg='white',
                  command=self.add_keyword_manual, cursor='hand2').pack(pady=2)
        tk.Button(list_btn_frame, text=self.tr('edit'), font=('Arial', 9), bg='#FF9800', fg='white',
                  command=self.edit_keyword_manual, cursor='hand2').pack(pady=2)
        tk.Button(list_btn_frame, text=self.tr('delete'), font=('Arial', 9), bg='#f44336', fg='white',
                  command=self.delete_keyword_manual, cursor='hand2').pack(pady=2)

        # Preview và Export
        tk.Label(main_frame, text=self.tr('preview_export'), font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        self.preview_text = scrolledtext.ScrolledText(main_frame, height=5, wrap=tk.WORD, font=('Consolas', 10),
                                                      bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.preview_text.pack(fill='both', expand=True, pady=5)

        action_frame = tk.Frame(main_frame, bg=self.bg_color)
        action_frame.pack(fill='x', pady=5)
        tk.Button(action_frame, text=self.tr('preview_btn'), font=('Arial', 10), bg='#2196F3', fg='white',
                  command=self.preview_mask, cursor='hand2').pack(side='left', padx=5)
        tk.Button(action_frame, text=self.tr('export_btn'), font=('Arial', 10), bg='#4CAF50', fg='white',
                  command=self.export_mask_result, cursor='hand2').pack(side='left', padx=5)

    # ==================== MENU UNMASK ====================
    def show_unmask_menu(self):
        self.clear_frame()

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_home,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('unmask'),
            font=('Arial', 20, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        menu_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        menu_frame.pack(expand=True)

        tk.Label(
            menu_frame,
            text=self.tr('choose_unmask_type'),
            font=('Arial', 16),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(pady=20)

        btn_frame = tk.Frame(menu_frame, bg=self.bg_color)
        btn_frame.pack()

        tk.Button(
            btn_frame,
            text=self.tr('unmask_from_file'),
            font=('Arial', 14),
            width=25,
            height=2,
            bg='#FF9800',
            fg='white',
            command=self.show_unmask_file,
            cursor='hand2'
        ).pack(side='left', padx=20)

        tk.Button(
            btn_frame,
            text=self.tr('unmask_from_text'),
            font=('Arial', 14),
            width=25,
            height=2,
            bg='#9C27B0',
            fg='white',
            command=self.show_unmask_text,
            cursor='hand2'
        ).pack(side='left', padx=20)

    # ==================== UNMASK TỪ FILE ====================
    def show_unmask_file(self):
        self.clear_frame()

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_unmask_menu,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('unmask_from_file'),
            font=('Arial', 18, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        main_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Row 1: File mask
        row1 = tk.Frame(main_frame, bg=self.bg_color)
        row1.pack(fill='x', pady=5)

        tk.Label(row1, text=self.tr('file_mask'), font=('Arial', 11), fg=self.fg_color, bg=self.bg_color).pack(
            side='left', padx=5)
        self.mask_file_label = tk.Label(row1, text=self.tr('no_file'), font=('Arial', 10), fg='#ff9800', bg=self.bg_color)
        self.mask_file_label.pack(side='left', padx=10)
        tk.Button(row1, text=self.tr('choose_file'), font=('Arial', 10), bg='#2196F3', fg='white',
                  command=self.load_mask_file_unmask, cursor='hand2').pack(side='left', padx=5)

        self.mask_text_input = scrolledtext.ScrolledText(main_frame, height=6, wrap=tk.WORD, font=('Consolas', 10),
                                                         bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.mask_text_input.pack(fill='both', expand=True, pady=5)

        # Row 2: File key
        row2 = tk.Frame(main_frame, bg=self.bg_color)
        row2.pack(fill='x', pady=5)

        tk.Label(row2, text=self.tr('file_key'), font=('Arial', 11), fg=self.fg_color, bg=self.bg_color).pack(
            side='left', padx=5)
        self.key_file_label = tk.Label(row2, text=self.tr('no_file'), font=('Arial', 10), fg='#ff9800', bg=self.bg_color)
        self.key_file_label.pack(side='left', padx=10)
        tk.Button(row2, text=self.tr('choose_file'), font=('Arial', 10), bg='#FF9800', fg='white',
                  command=self.load_key_file_unmask, cursor='hand2').pack(side='left', padx=5)

        self.key_text_input = scrolledtext.ScrolledText(main_frame, height=4, wrap=tk.WORD, font=('Consolas', 10),
                                                        bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.key_text_input.pack(fill='both', expand=True, pady=5)

        # Row 3: Giải mã
        row3 = tk.Frame(main_frame, bg=self.bg_color)
        row3.pack(fill='x', pady=10)

        tk.Button(row3, text=self.tr('unmask_btn'), font=('Arial', 14, 'bold'), bg='#4CAF50', fg='white',
                  command=self.unmask_from_file, cursor='hand2', relief='raised', bd=3, padx=30, pady=8).pack()

        # Row 4: Kết quả
        row4 = tk.Frame(main_frame, bg=self.bg_color)
        row4.pack(fill='both', expand=True, pady=5)

        tk.Label(row4, text=self.tr('result'), font=('Arial', 12, 'bold'), fg=self.fg_color, bg=self.bg_color).pack(
            anchor='w', padx=5)

        self.unmask_result = scrolledtext.ScrolledText(row4, height=6, wrap=tk.WORD, font=('Consolas', 10),
                                                       bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.unmask_result.pack(fill='both', expand=True, pady=5)

        tk.Button(row4, text=self.tr('save_result'), font=('Arial', 10), bg='#9C27B0', fg='white',
                  command=self.save_unmask_result, cursor='hand2').pack(pady=5)

    # ==================== UNMASK TỪ VĂN BẢN ====================
    def show_unmask_text(self):
        self.clear_frame()

        self.current_frame = tk.Frame(self.root, bg=self.bg_color)
        self.current_frame.pack(fill='both', expand=True)

        header = tk.Frame(self.current_frame, bg=self.bg_color)
        header.pack(fill='x', padx=20, pady=10)

        tk.Button(
            header,
            text=self.tr('back'),
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.show_unmask_menu,
            cursor='hand2'
        ).pack(side='left')

        tk.Label(
            header,
            text=self.tr('unmask_from_text'),
            font=('Arial', 18, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        ).pack(side='left', padx=20)

        main_frame = tk.Frame(self.current_frame, bg=self.bg_color)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Nội dung mask
        tk.Label(main_frame, text="Nội dung đã che giấu (mask):", font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        self.unmask_text_input = scrolledtext.ScrolledText(main_frame, height=6, wrap=tk.WORD, font=('Consolas', 10),
                                                           bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.unmask_text_input.pack(fill='both', expand=True, pady=5)
        self.unmask_text_input.insert('1.0', self.tr('enter_mask'))

        # Key với hướng dẫn
        tk.Label(main_frame, text="Key (định dạng JSON key-value):", font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        hint_label = tk.Label(main_frame, text=self.tr('key_hint'),
                              font=('Arial', 9), fg='#888888', bg=self.bg_color)
        hint_label.pack(anchor='w', padx=5)

        self.unmask_key_input = scrolledtext.ScrolledText(main_frame, height=4, wrap=tk.WORD, font=('Consolas', 10),
                                                          bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.unmask_key_input.pack(fill='both', expand=True, pady=5)
        self.unmask_key_input.insert('1.0', self.tr('key_placeholder'))

        # Giải mã
        tk.Button(main_frame, text=self.tr('unmask_text_btn'), font=('Arial', 14, 'bold'), bg='#4CAF50', fg='white',
                  command=self.unmask_from_text, cursor='hand2', relief='raised', bd=3, padx=30, pady=8).pack(pady=10)

        # Kết quả
        tk.Label(main_frame, text=self.tr('result'), font=('Arial', 12, 'bold'), fg=self.fg_color,
                 bg=self.bg_color).pack(anchor='w', padx=5)

        self.unmask_text_result = scrolledtext.ScrolledText(main_frame, height=6, wrap=tk.WORD, font=('Consolas', 10),
                                                            bg='#2d2d2d', fg='#00ff00', insertbackground='white')
        self.unmask_text_result.pack(fill='both', expand=True, pady=5)

        tk.Button(main_frame, text=self.tr('save_result'), font=('Arial', 10), bg='#9C27B0', fg='white',
                  command=self.save_unmask_text_result, cursor='hand2').pack(pady=5)

    # ==================== HÀM TỰ ĐỘNG PHÁT HIỆN ====================
    def auto_detect_keywords(self):
        """Tự động phát hiện dữ liệu nhạy cảm từ văn bản"""
        text = self.input_text.get('1.0', tk.END).strip()
        if not text:
            messagebox.showwarning(self.tr('warning_no_data'), self.tr('warning_no_data'))
            return

        detected = detect_sensitive_data(text)

        if not detected:
            messagebox.showinfo("ℹ️", "Không tìm thấy dữ liệu nhạy cảm nào!")
            return

        count = 0
        for value in detected:
            existing = list(self.keyword_listbox.get(0, tk.END))
            if value not in existing:
                self.keyword_listbox.insert(tk.END, value)
                count += 1

        messagebox.showinfo("✅", self.tr('success_auto_detect').format(count))

    # ==================== HÀM XỬ LÝ MASK ====================
    def load_file_for_mask(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if file_path:
            content = read_file(file_path)
            if content:
                self.input_text.delete('1.0', tk.END)
                self.input_text.insert('1.0', content)
                self.file_label.config(text=os.path.basename(file_path), fg='#4CAF50')
                self.current_file_name = os.path.splitext(os.path.basename(file_path))[0]

    def mark_keyword_from_text(self):
        try:
            selected = self.input_text.get(tk.SEL_FIRST, tk.SEL_LAST)
        except:
            messagebox.showwarning("⚠️", self.tr('warning_select_keyword'))
            return

        if selected.strip():
            self.keyword_listbox.insert(tk.END, selected.strip())

    def add_keyword_manual(self):
        dialog = tk.Toplevel(self.root)
        dialog.title(self.tr('add'))
        dialog.geometry("300x120")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Nhập từ khóa mới:").pack(pady=5)
        entry = tk.Entry(dialog, width=30)
        entry.pack(pady=5)
        entry.focus()

        def add():
            kw = entry.get().strip()
            if kw:
                self.keyword_listbox.insert(tk.END, kw)
                dialog.destroy()

        tk.Button(dialog, text=self.tr('add'), command=add).pack(pady=5)
        dialog.bind('<Return>', lambda e: add())

    def edit_keyword_manual(self):
        selection = self.keyword_listbox.curselection()
        if not selection:
            messagebox.showwarning("⚠️", self.tr('warning_no_keyword'))
            return

        old_kw = self.keyword_listbox.get(selection[0])

        dialog = tk.Toplevel(self.root)
        dialog.title(self.tr('edit'))
        dialog.geometry("300x120")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Sửa từ khóa:").pack(pady=5)
        entry = tk.Entry(dialog, width=30)
        entry.insert(0, old_kw)
        entry.pack(pady=5)
        entry.focus()

        def edit():
            new_kw = entry.get().strip()
            if new_kw:
                self.keyword_listbox.delete(selection[0])
                self.keyword_listbox.insert(selection[0], new_kw)
                dialog.destroy()

        tk.Button(dialog, text=self.tr('edit'), command=edit).pack(pady=5)
        dialog.bind('<Return>', lambda e: edit())

    def delete_keyword_manual(self):
        selection = self.keyword_listbox.curselection()
        if not selection:
            messagebox.showwarning("⚠️", self.tr('warning_no_keyword'))
            return
        self.keyword_listbox.delete(selection[0])

    def preview_mask(self):
        text = self.input_text.get('1.0', tk.END).strip()
        if not text:
            messagebox.showwarning("⚠️", self.tr('warning_no_data'))
            return

        keywords = list(self.keyword_listbox.get(0, tk.END))
        mapping = {}
        masked = text

        for kw in keywords:
            if kw and kw in masked:
                mask = generate_mask()
                mapping[kw] = mask
                masked = masked.replace(kw, mask)

        self.preview_text.delete('1.0', tk.END)
        self.preview_text.insert('1.0', masked)
        self.current_mapping = mapping

        messagebox.showinfo("✅", self.tr('success_found').format(len(mapping)))

    def export_mask_result(self):
        content = self.preview_text.get('1.0', tk.END).strip()
        if not content:
            messagebox.showwarning("⚠️", self.tr('warning_preview_first'))
            return

        default_name = "masked"
        if self.current_file_name:
            default_name = f"{self.current_file_name}_mask"

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
            initialfile=default_name
        )

        if file_path:
            write_file(file_path, content)
            base_name = os.path.splitext(file_path)[0]
            mapping_path = f"{base_name}_key.json"

            with open(mapping_path, 'w', encoding='utf-8') as f:
                json.dump(self.current_mapping, f, ensure_ascii=False, indent=2)

            messagebox.showinfo("✅", self.tr('success_saved').format(file_path, mapping_path))

    # ==================== HÀM XỬ LÝ UNMASK ====================
    def load_mask_file_unmask(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if file_path:
            content = read_file(file_path)
            if content:
                self.mask_text_input.delete('1.0', tk.END)
                self.mask_text_input.insert('1.0', content)
                self.mask_file_label.config(text=os.path.basename(file_path), fg='#4CAF50')

    def load_key_file_unmask(self):
        file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = json.load(f)
                display = json.dumps(content, ensure_ascii=False, indent=2)
                self.key_text_input.delete('1.0', tk.END)
                self.key_text_input.insert('1.0', display)
                self.key_file_label.config(text=os.path.basename(file_path), fg='#4CAF50')
                self.mapping_path = file_path
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể đọc file key: {e}")

    def unmask_from_file(self):
        if not self.mapping_path:
            messagebox.showwarning("⚠️", self.tr('warning_choose_key'))
            return

        masked_text = self.mask_text_input.get('1.0', tk.END).strip()
        if not masked_text:
            messagebox.showwarning("⚠️", self.tr('warning_choose_mask'))
            return

        try:
            with open(self.mapping_path, 'r', encoding='utf-8') as f:
                mapping = json.load(f)

            restored = unmask_data(masked_text, mapping)
            self.unmask_result.delete('1.0', tk.END)
            self.unmask_result.insert('1.0', restored)
            messagebox.showinfo("✅", self.tr('success_unmask').format(len(mapping)))
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

    def save_unmask_result(self):
        content = self.unmask_result.get('1.0', tk.END).strip()
        if not content:
            messagebox.showwarning("⚠️", self.tr('warning_no_file'))
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
            initialfile="restored"
        )
        if file_path:
            write_file(file_path, content)
            messagebox.showinfo("✅", self.tr('success_saved_file').format(file_path))

    def unmask_from_text(self):
        masked_text = self.unmask_text_input.get('1.0', tk.END).strip()
        if not masked_text:
            messagebox.showwarning("⚠️", self.tr('warning_enter_mask'))
            return

        key_text = self.unmask_key_input.get('1.0', tk.END).strip()
        if not key_text:
            messagebox.showwarning("⚠️", self.tr('warning_enter_key'))
            return

        try:
            mapping = json.loads(key_text)
            restored = unmask_data(masked_text, mapping)
            self.unmask_text_result.delete('1.0', tk.END)
            self.unmask_text_result.insert('1.0', restored)
            messagebox.showinfo("✅", self.tr('success_unmask').format(len(mapping)))
        except json.JSONDecodeError:
            messagebox.showerror("Lỗi", self.tr('error_key_invalid'))
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

    def save_unmask_text_result(self):
        content = self.unmask_text_result.get('1.0', tk.END).strip()
        if not content:
            messagebox.showwarning("⚠️", self.tr('warning_no_file'))
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
            initialfile="restored"
        )
        if file_path:
            write_file(file_path, content)
            messagebox.showinfo("✅", self.tr('success_saved_file').format(file_path))

    # ==================== THEME ====================
    def toggle_theme(self):
        if self.bg_color == "#1e1e1e":
            self.bg_color = "#f0f0f0"
            self.fg_color = "#000000"
        else:
            self.bg_color = "#1e1e1e"
            self.fg_color = "#ffffff"

        self.show_home()
        mode = self.tr('dark') if self.bg_color == "#1e1e1e" else self.tr('light')
        messagebox.showinfo("🎨", self.tr('theme_changed').format(mode))

    # ==================== EXIT ====================
    def exit_app(self):
        if messagebox.askyesno(self.tr('confirm_exit'), self.tr('confirm_exit')):
            self.root.quit()
            self.root.destroy()


def main():
    root = tk.Tk()
    app = AnonymizerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()