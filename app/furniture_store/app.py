import tkinter as tk
from tkinter import font, messagebox, Canvas, Scrollbar, Frame, Label, Entry, Button, Text, Toplevel, filedialog, END, Menu, ttk
import os
import pymysql
import pymysql.cursors
from PIL import Image, ImageTk
from datetime import datetime
import random

# ==========================================
# КОНФИГУРАЦИЯ
# ==========================================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'furniture_store',
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

COLOR_MAIN_BG = "#FFFFFF"
COLOR_HEADER_BG = "#00FFFF"
COLOR_ACCENT = "#0000FF"
COLOR_DISCOUNT_BG = "#008080"
COLOR_OUT_OF_STOCK_BG = "#D3D3D3"
COLOR_TEXT_ON_ACCENT = "#FFFFFF"
COLOR_FORM_BG = "#F9F9F9"
COLOR_BTN_NAV = "#E0E0E0"
COLOR_BTN_NAV_ACTIVE = "#0000FF"
FONT_NAME = "Calibri"

IMAGES_DIR = os.path.join("static", "images")
MAX_IMAGE_SIZE = (300, 200)

# ==========================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ==========================================
def setup_clipboard_menu(entry_widget):
    menu = Menu(entry_widget, tearoff=0)
    menu.add_command(label="Вырезать", command=lambda: entry_widget.event_generate("<<Cut>>"))
    menu.add_command(label="Копировать", command=lambda: entry_widget.event_generate("<<Copy>>"))
    menu.add_command(label="Вставить", command=lambda: entry_widget.event_generate("<<Paste>>"))
    def show_menu(event):
        menu.post(event.x_root, event.y_root)
    entry_widget.bind("<Button-3>", show_menu)

def get_db_connection():
    try:
        return pymysql.connect(**DB_CONFIG)
    except pymysql.Error as e:
        messagebox.showerror("Ошибка подключения", f"Не удалось подключиться к базе данных:\n{e}")
        return None

# --- Товары ---
def fetch_all_products():
    conn = get_db_connection()
    if not conn: return None
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT i.id_item, i.article, i.name, i.photo_file, i.price, 
                       i.discount_percent, i.quantity, i.unit_name, i.description,
                       c.name as category_name, c.id_category,
                       m.name as manufacturer_name, m.id_manufacturer,
                       s.name as supplier_name, s.id_supplier
                FROM items i
                LEFT JOIN categories c ON i.id_category = c.id_category
                LEFT JOIN manufacturers m ON i.id_manufacturer = m.id_manufacturer
                LEFT JOIN suppliers s ON i.id_supplier = s.id_supplier
                ORDER BY i.id_item
            """)
            return cursor.fetchall()
    except pymysql.Error as e:
        messagebox.showerror("Ошибка", str(e))
        return None
    finally:
        conn.close()

def fetch_catalog_data():
    conn = get_db_connection()
    if not conn: return None, None, None
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id_category, name FROM categories ORDER BY name")
            categories = cursor.fetchall()
            cursor.execute("SELECT id_manufacturer, name FROM manufacturers ORDER BY name")
            manufacturers = cursor.fetchall()
            cursor.execute("SELECT id_supplier, name FROM suppliers ORDER BY name")
            suppliers = cursor.fetchall()
            return categories, manufacturers, suppliers
    except pymysql.Error as e:
        messagebox.showerror("Ошибка", str(e))
        return None, None, None
    finally:
        conn.close()

def insert_product(data):
    conn = get_db_connection()
    if not conn: return False, "Нет подключения"
    try:
        with conn.cursor() as cursor:
            cursor.execute("""INSERT INTO items (article, name, unit_name, price, id_supplier, 
                                   id_manufacturer, id_category, discount_percent, 
                                   quantity, description, photo_file)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (data['article'], data['name'], data['unit_name'], data['price'],
                 data['id_supplier'], data['id_manufacturer'], data['id_category'],
                 data['discount_percent'], data['quantity'], data['description'], data['photo_file']))
            conn.commit()
            return True, cursor.lastrowid
    except pymysql.Error as e: return False, str(e)
    finally: conn.close()

def update_product(item_id, data):
    conn = get_db_connection()
    if not conn: return False, "Нет подключения"
    try:
        with conn.cursor() as cursor:
            cursor.execute("""UPDATE items SET article=%s, name=%s, unit_name=%s, price=%s,
                       id_supplier=%s, id_manufacturer=%s, id_category=%s,
                       discount_percent=%s, quantity=%s, description=%s, photo_file=%s
                WHERE id_item = %s""",
                (data['article'], data['name'], data['unit_name'], data['price'],
                 data['id_supplier'], data['id_manufacturer'], data['id_category'],
                 data['discount_percent'], data['quantity'], data['description'], data['photo_file'], item_id))
            conn.commit()
            return True, "Обновлено"
    except pymysql.Error as e: return False, str(e)
    finally: conn.close()

def delete_product_from_db(item_id):
    conn = get_db_connection()
    if not conn: return False, "Нет подключения"
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id_order FROM order_items WHERE id_item = %s LIMIT 1", (item_id,))
            if cursor.fetchone(): return False, "Товар присутствует в заказе. Удаление невозможно."
            cursor.execute("DELETE FROM items WHERE id_item = %s", (item_id,))
            conn.commit()
            return True, "Товар удалён"
    except pymysql.Error as e: return False, str(e)
    finally: conn.close()

# --- Заказы ---
def fetch_all_orders():
    conn = get_db_connection()
    if not conn: return None
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT o.id_order, o.article, o.order_date, o.delivery_date, o.delivery_code,
                       s.address, st.status_text, st.id_status, u.name as user_name
                FROM orders o
                JOIN stores s ON o.id_store = s.id_store
                JOIN orders_statuses st ON o.id_status = st.id_status
                JOIN users u ON o.id_user = u.id_user
                ORDER BY o.id_order DESC
            """)
            return cursor.fetchall()
    except pymysql.Error as e:
        messagebox.showerror("Ошибка", str(e))
        return None
    finally:
        conn.close()

def fetch_order_references():
    conn = get_db_connection()
    if not conn: return None, None
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id_status, status_text FROM orders_statuses ORDER BY id_status")
            statuses = cursor.fetchall()
            cursor.execute("SELECT id_store, address FROM stores ORDER BY address")
            stores = cursor.fetchall()
            return statuses, stores
    except pymysql.Error as e:
        messagebox.showerror("Ошибка", str(e))
        return None, None
    finally:
        conn.close()

def insert_order(data, user_id):
    conn = get_db_connection()
    if not conn: return False, "Нет подключения"
    try:
        with conn.cursor() as cursor:
            delivery_code = random.randint(100, 999)
            cursor.execute("""INSERT INTO orders (article, order_date, delivery_date, id_store, id_user, delivery_code, id_status)
                VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (data['article'], data['order_date'], data['delivery_date'], 
                 data['id_store'], user_id, delivery_code, data['id_status']))
            conn.commit()
            return True, cursor.lastrowid
    except pymysql.Error as e: return False, str(e)
    finally: conn.close()

def update_order(order_id, data):
    conn = get_db_connection()
    if not conn: return False, "Нет подключения"
    try:
        with conn.cursor() as cursor:
            cursor.execute("""UPDATE orders SET article=%s, order_date=%s, delivery_date=%s, 
                       id_store=%s, id_status=%s WHERE id_order = %s""",
                (data['article'], data['order_date'], data['delivery_date'], 
                 data['id_store'], data['id_status'], order_id))
            conn.commit()
            return True, "Заказ обновлён"
    except pymysql.Error as e: return False, str(e)
    finally: conn.close()

def delete_order_from_db(order_id):
    conn = get_db_connection()
    if not conn: return False, "Нет подключения"
    try:
        with conn.cursor() as cursor:
            # Сначала удаляем позиции заказа, чтобы не нарушить внешний ключ
            cursor.execute("DELETE FROM order_items WHERE id_order = %s", (order_id,))
            cursor.execute("DELETE FROM orders WHERE id_order = %s", (order_id,))
            conn.commit()
            return True, "Заказ удалён"
    except pymysql.Error as e: return False, str(e)
    finally: conn.close()

# --- Утилиты ---
def load_image(path, max_width=100, max_height=100):
    try:
        img = Image.open(path)
        img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception: return None

def resize_and_save_image(source_path):
    try:
        img = Image.open(source_path)
        img.thumbnail(MAX_IMAGE_SIZE, Image.Resampling.LANCZOS)
        filename = f"item_{int(datetime.now().timestamp())}.jpg"
        dest_path = os.path.join(IMAGES_DIR, filename)
        if img.mode in ("RGBA", "P"): img = img.convert("RGB")
        img.save(dest_path, "JPEG")
        return filename
    except Exception as e:
        messagebox.showerror("Ошибка изображения", str(e))
        return None

def delete_old_image(filename):
    if filename and filename not in ('picture.png', 'icon.jpg', 'icon.ico'):
        path = os.path.join(IMAGES_DIR, filename)
        if os.path.exists(path):
            try: os.remove(path)
            except Exception: pass

# ==========================================
# ПРОКРУЧИВАЕМЫЙ ФРЕЙМ
# ==========================================
class ScrollableFrame(Frame):
    def __init__(self, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)
        self.canvas = Canvas(self, bg=COLOR_MAIN_BG, highlightthickness=0)
        self.scrollbar = Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg=COLOR_MAIN_BG)
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

# ==========================================
# ОКНО РЕДАКТИРОВАНИЯ ТОВАРА
# ==========================================
class ProductEditWindow(Toplevel):
    def __init__(self, parent, product=None, on_save=None, on_delete=None):
        super().__init__(parent)
        self.parent = parent; self.product = product
        self.on_save = on_save; self.on_delete = on_delete
        self.current_image_filename = product['photo_file'] if product else None
        self.title("Редактирование товара" if product else "Добавление нового товара")
        self.geometry("850x720")
        self.configure(bg=COLOR_FORM_BG)
        self.resizable(False, False)
        self.transient(parent); self.grab_set()
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.categories, self.manufacturers, self.suppliers = fetch_catalog_data()
        self.create_widgets()
        if product: self.load_product_data(product)

    def create_widgets(self):
        header_frame = Frame(self, bg=COLOR_HEADER_BG, height=50)
        header_frame.pack(fill="x"); header_frame.pack_propagate(False)
        Label(header_frame, text=self.title(), font=(FONT_NAME, 14, "bold"), bg=COLOR_HEADER_BG).pack(pady=12)
        
        main_frame = Frame(self, bg=COLOR_FORM_BG, padx=20, pady=15)
        main_frame.pack(fill="both", expand=True)
        row = 0
        
        if self.product:
            id_frame = Frame(main_frame, bg=COLOR_FORM_BG)
            id_frame.grid(row=row, column=0, columnspan=4, sticky="w", pady=5)
            Label(id_frame, text="ID товара:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).pack(side="left")
            Label(id_frame, text=str(self.product['id_item']), font=(FONT_NAME, 10, "bold"), bg="#E0E0E0", relief="sunken", anchor="w", width=10).pack(side="left", padx=5)
            row += 1

        photo_frame = Frame(main_frame, bg=COLOR_FORM_BG)
        photo_frame.grid(row=row, column=0, columnspan=4, pady=10, sticky="w")
        Label(photo_frame, text="Фото товара:", font=(FONT_NAME, 10, "bold"), bg=COLOR_FORM_BG).pack(side="left", padx=(0, 10))
        self.photo_label = Label(photo_frame, bg="#EEEEEE", width=25, height=10, relief="sunken")
        self.photo_label.pack(side="left", padx=(0, 10))
        btn_frame = Frame(photo_frame, bg=COLOR_FORM_BG)
        btn_frame.pack(side="left")
        Button(btn_frame, text="Выбрать файл", command=self.choose_image, bg=COLOR_ACCENT, fg=COLOR_TEXT_ON_ACCENT, font=(FONT_NAME, 9), width=15).pack(pady=2)
        Label(btn_frame, text="(макс. 300×200 px)", font=(FONT_NAME, 8), bg=COLOR_FORM_BG, fg="gray").pack(pady=5)
        row += 1

        Frame(main_frame, bg="#CCCCCC", height=2).grid(row=row, column=0, columnspan=4, sticky="ew", pady=10); row += 1

        Label(main_frame, text="Артикул *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=row, column=0, sticky="e", padx=5, pady=3)
        self.article_var = tk.StringVar()
        self.article_entry = Entry(main_frame, textvariable=self.article_var, width=35, font=(FONT_NAME, 10))
        self.article_entry.grid(row=row, column=1, sticky="w", padx=5, pady=3)
        Label(main_frame, text="(6 символов)", font=(FONT_NAME, 8), bg=COLOR_FORM_BG, fg="gray").grid(row=row, column=2, sticky="w", padx=5)
        row += 1

        Label(main_frame, text="Наименование *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=row, column=0, sticky="e", padx=5, pady=3)
        self.name_var = tk.StringVar()
        self.name_entry = Entry(main_frame, textvariable=self.name_var, width=35, font=(FONT_NAME, 10))
        self.name_entry.grid(row=row, column=1, columnspan=2, sticky="w", padx=5, pady=3)
        row += 1

        Label(main_frame, text="Категория *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=row, column=0, sticky="e", padx=5, pady=3)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(main_frame, textvariable=self.category_var, width=32, state="readonly", font=(FONT_NAME, 10))
        self.category_combo.grid(row=row, column=1, columnspan=2, sticky="w", padx=5, pady=3)
        if self.categories: self.category_combo['values'] = [f"{c['id_category']} - {c['name']}" for c in self.categories]
        row += 1

        Label(main_frame, text="Производитель *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=row, column=0, sticky="e", padx=5, pady=3)
        self.manufacturer_var = tk.StringVar()
        self.manufacturer_combo = ttk.Combobox(main_frame, textvariable=self.manufacturer_var, width=32, state="readonly", font=(FONT_NAME, 10))
        self.manufacturer_combo.grid(row=row, column=1, columnspan=2, sticky="w", padx=5, pady=3)
        if self.manufacturers: self.manufacturer_combo['values'] = [f"{m['id_manufacturer']} - {m['name']}" for m in self.manufacturers]
        row += 1

        Label(main_frame, text="Поставщик *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=row, column=0, sticky="e", padx=5, pady=3)
        self.supplier_var = tk.StringVar()
        self.supplier_combo = ttk.Combobox(main_frame, textvariable=self.supplier_var, width=32, state="readonly", font=(FONT_NAME, 10))
        self.supplier_combo.grid(row=row, column=1, columnspan=2, sticky="w", padx=5, pady=3)
        if self.suppliers: self.supplier_combo['values'] = [f"{s['id_supplier']} - {s['name']}" for s in self.suppliers]
        row += 1

        # Правая колонка
        Label(main_frame, text="Цена (руб.) *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=1, column=2, sticky="e", padx=5, pady=3)
        self.price_var = tk.StringVar()
        self.price_entry = Entry(main_frame, textvariable=self.price_var, width=20, font=(FONT_NAME, 10))
        self.price_entry.grid(row=1, column=3, sticky="w", padx=5, pady=3)
        Label(main_frame, text="(0.00 - 999.99)", font=(FONT_NAME, 8), bg=COLOR_FORM_BG, fg="gray").grid(row=2, column=3, sticky="w", padx=5)
        
        Label(main_frame, text="Ед. измерения:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=3, column=2, sticky="e", padx=5, pady=3)
        self.unit_var = tk.StringVar(value="шт.")
        Entry(main_frame, textvariable=self.unit_var, width=20, font=(FONT_NAME, 10)).grid(row=3, column=3, sticky="w", padx=5, pady=3)
        
        Label(main_frame, text="Количество *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=5, column=2, sticky="e", padx=5, pady=3)
        self.quantity_var = tk.StringVar()
        self.quantity_entry = Entry(main_frame, textvariable=self.quantity_var, width=20, font=(FONT_NAME, 10))
        self.quantity_entry.grid(row=5, column=3, sticky="w", padx=5, pady=3)
        Label(main_frame, text="(0 - 9.99)", font=(FONT_NAME, 8), bg=COLOR_FORM_BG, fg="gray").grid(row=6, column=3, sticky="w", padx=5)
        
        Label(main_frame, text="Скидка *:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="e", width=15).grid(row=7, column=2, sticky="e", padx=5, pady=3)
        self.discount_var = tk.StringVar(value="0.00")
        self.discount_entry = Entry(main_frame, textvariable=self.discount_var, width=20, font=(FONT_NAME, 10))
        self.discount_entry.grid(row=7, column=3, sticky="w", padx=5, pady=3)
        Label(main_frame, text="(0.00 - 0.99)", font=(FONT_NAME, 8), bg=COLOR_FORM_BG, fg="gray").grid(row=8, column=3, sticky="w", padx=5)

        Label(main_frame, text="Описание:", font=(FONT_NAME, 10), bg=COLOR_FORM_BG, anchor="ne", width=15).grid(row=9, column=0, sticky="ne", padx=5, pady=5)
        self.description_text = Text(main_frame, width=65, height=4, font=(FONT_NAME, 10))
        self.description_text.grid(row=9, column=1, columnspan=3, sticky="w", padx=5, pady=5)

        btn_frame = Frame(main_frame, bg=COLOR_FORM_BG)
        btn_frame.grid(row=10, column=0, columnspan=4, pady=20)
        Button(btn_frame, text="💾 Сохранить", command=self.save_product, bg="#28A745", fg="white", font=(FONT_NAME, 11, "bold"), width=15, height=2).pack(side="left", padx=10)
        Button(btn_frame, text="❌ Отмена", command=self.on_closing, bg="#6C757D", fg="white", font=(FONT_NAME, 11), width=15, height=2).pack(side="left", padx=10)
        if self.product:
            Button(btn_frame, text="️ Удалить", command=self.confirm_delete, bg="#DC3545", fg="white", font=(FONT_NAME, 11), width=15, height=2).pack(side="left", padx=10)
        Label(main_frame, text="* — обязательные поля", font=(FONT_NAME, 9), bg=COLOR_FORM_BG, fg="gray").grid(row=11, column=0, columnspan=4, pady=5)

    def load_product_data(self, product):
        self.article_var.set(product['article'] or "")
        self.name_var.set(product['name'] or "")
        self.description_text.insert("1.0", product['description'] or "")
        self.price_var.set(f"{float(product['price']):.2f}")
        self.unit_var.set(product['unit_name'] or "шт.")
        self.quantity_var.set(f"{float(product['quantity']):.2f}" if product['quantity'] else "0.00")
        self.discount_var.set(f"{float(product['discount_percent']):.2f}" if product['discount_percent'] else "0.00")
        if product['id_category']:
            for c in (self.categories or []):
                if c['id_category'] == product['id_category']: self.category_var.set(f"{c['id_category']} - {c['name']}"); break
        if product['id_manufacturer']:
            for m in (self.manufacturers or []):
                if m['id_manufacturer'] == product['id_manufacturer']: self.manufacturer_var.set(f"{m['id_manufacturer']} - {m['name']}"); break
        if product['id_supplier']:
            for s in (self.suppliers or []):
                if s['id_supplier'] == product['id_supplier']: self.supplier_var.set(f"{s['id_supplier']} - {s['name']}"); break
        if product['photo_file']:
            path = os.path.join(IMAGES_DIR, product['photo_file'])
            img = load_image(path, 200, 150)
            if img: self.photo_label.configure(image=img, width=200, height=150); self.photo_label.image = img

    def choose_image(self):
        filepath = filedialog.askopenfilename(title="Выберите изображение", filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif")])
        if not filepath: return
        new_filename = resize_and_save_image(filepath)
        if not new_filename: return
        if self.current_image_filename: delete_old_image(self.current_image_filename)
        self.current_image_filename = new_filename
        path = os.path.join(IMAGES_DIR, new_filename)
        img = load_image(path, 200, 150)
        if img: self.photo_label.configure(image=img, width=200, height=150); self.photo_label.image = img

    def _parse_id_from_combo(self, value):
        if not value or ' - ' not in value: return None
        return int(value.split(' - ')[0])

    def _validate_float(self, value, field_name, min_val=0, max_val=999.99):
        try:
            f = float(value)
            if f < min_val or f > max_val: return None, f"Поле '{field_name}' должно быть от {min_val} до {max_val}."
            return round(f, 2), None
        except (ValueError, TypeError): return None, f"Поле '{field_name}' должно быть числом."

    def save_product(self):
        article = self.article_var.get().strip()
        name = self.name_var.get().strip()
        if not article: messagebox.showwarning("Ошибка", "Поле 'Артикул' обязательно."); return
        if len(article) != 6: messagebox.showwarning("Ошибка", "Артикул должен состоять ровно из 6 символов."); return
        if not name: messagebox.showwarning("Ошибка", "Поле 'Наименование' обязательно."); return
        
        category_id = self._parse_id_from_combo(self.category_var.get())
        manufacturer_id = self._parse_id_from_combo(self.manufacturer_var.get())
        supplier_id = self._parse_id_from_combo(self.supplier_var.get())
        if not category_id or not manufacturer_id or not supplier_id:
            messagebox.showwarning("Ошибка", "Заполните все выпадающие списки."); return

        price, err = self._validate_float(self.price_var.get().strip(), "Цена", 0, 999.99)
        if err: messagebox.showwarning("Ошибка", err); return
        quantity, err = self._validate_float(self.quantity_var.get().strip(), "Количество", 0, 9.99)
        if err: messagebox.showwarning("Ошибка", err); return
        discount, err = self._validate_float(self.discount_var.get().strip(), "Скидка", 0, 0.99)
        if err: messagebox.showwarning("Ошибка", err); return

        data = {
            'article': article, 'name': name, 'unit_name': self.unit_var.get().strip() or "шт.", 'price': price,
            'id_supplier': supplier_id, 'id_manufacturer': manufacturer_id, 'id_category': category_id, 
            'discount_percent': discount, 'quantity': quantity, 
            'description': self.description_text.get("1.0", END).strip(), 
            'photo_file': self.current_image_filename or "picture.png"
        }

        if self.product:
            ok, msg = update_product(self.product['id_item'], data)
            if ok: messagebox.showinfo("Успешно", "Товар обновлён."); self.on_save() if self.on_save else None; self.destroy()
            else: messagebox.showerror("Ошибка", msg)
        else:
            ok, result = insert_product(data)
            if ok: messagebox.showinfo("Успешно", f"Товар добавлен (ID: {result})."); self.on_save() if self.on_save else None; self.destroy()
            else: messagebox.showerror("Ошибка", msg)

    def confirm_delete(self):
        if messagebox.askyesno("Подтверждение", f"Удалить товар '{self.product['name']}'?"):
            ok, msg = delete_product_from_db(self.product['id_item'])
            if ok:
                if self.current_image_filename: delete_old_image(self.current_image_filename)
                messagebox.showinfo("Удалено", msg); self.on_delete() if self.on_delete else None; self.destroy()
            else: messagebox.showwarning("Невозможно", msg)

    def on_closing(self): self.destroy()

# ==========================================
# ОКНО РЕДАКТИРОВАНИЯ ЗАКАЗА
# ==========================================
class OrderEditWindow(Toplevel):
    def __init__(self, parent, order=None, on_save=None, on_delete=None):
        super().__init__(parent)
        self.parent = parent; self.order = order
        self.on_save = on_save; self.on_delete = on_delete
        
        self.title("Редактирование заказа" if order else "Добавление нового заказа")
        self.geometry("600x500")
        self.configure(bg=COLOR_FORM_BG)
        self.resizable(False, False)
        self.transient(parent); self.grab_set()
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        self.statuses, self.stores = fetch_order_references()
        self.create_widgets()
        if order: self.load_order_data(order)

    def create_widgets(self):
        header_frame = Frame(self, bg=COLOR_HEADER_BG, height=50)
        header_frame.pack(fill="x"); header_frame.pack_propagate(False)
        Label(header_frame, text=self.title(), font=(FONT_NAME, 14, "bold"), bg=COLOR_HEADER_BG).pack(pady=12)
        
        main_frame = Frame(self, bg=COLOR_FORM_BG, padx=30, pady=20)
        main_frame.pack(fill="both", expand=True)

        # ID
        if self.order:
            id_frame = Frame(main_frame, bg=COLOR_FORM_BG)
            id_frame.grid(row=0, column=0, columnspan=2, sticky="w", pady=5)
            Label(id_frame, text="ID заказа:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").pack(side="left")
            Label(id_frame, text=str(self.order['id_order']), font=(FONT_NAME, 11, "bold"), bg="#E0E0E0", relief="sunken", width=10).pack(side="left", padx=5)
            
            Label(id_frame, text="Код выдачи:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").pack(side="left", padx=(20,0))
            Label(id_frame, text=str(self.order['delivery_code']), font=(FONT_NAME, 11, "bold"), bg="#E0E0E0", relief="sunken", width=10).pack(side="left", padx=5)

        # Артикул
        Label(main_frame, text="Артикул *:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").grid(row=1, column=0, sticky="e", pady=8)
        self.article_var = tk.StringVar()
        self.article_entry = Entry(main_frame, textvariable=self.article_var, width=40, font=(FONT_NAME, 11))
        self.article_entry.grid(row=1, column=1, sticky="w", padx=10, pady=8)
        setup_clipboard_menu(self.article_entry)
        Label(main_frame, text="(например: А112Т4, 2, G843H5, 1)", font=(FONT_NAME, 9), bg=COLOR_FORM_BG, fg="gray").grid(row=2, column=1, sticky="w", padx=10)

        # Статус
        Label(main_frame, text="Статус *:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").grid(row=3, column=0, sticky="e", pady=8)
        self.status_var = tk.StringVar()
        self.status_combo = ttk.Combobox(main_frame, textvariable=self.status_var, width=37, state="readonly", font=(FONT_NAME, 11))
        self.status_combo.grid(row=3, column=1, sticky="w", padx=10, pady=8)
        if self.statuses: self.status_combo['values'] = [f"{s['id_status']} - {s['status_text']}" for s in self.statuses]

        # Адрес
        Label(main_frame, text="Адрес выдачи *:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").grid(row=4, column=0, sticky="e", pady=8)
        self.store_var = tk.StringVar()
        self.store_combo = ttk.Combobox(main_frame, textvariable=self.store_var, width=37, state="readonly", font=(FONT_NAME, 10))
        self.store_combo.grid(row=4, column=1, sticky="w", padx=10, pady=8)
        if self.stores: self.store_combo['values'] = [f"{st['id_store']} - {st['address']}" for st in self.stores]

        # Даты
        Label(main_frame, text="Дата заказа *:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").grid(row=5, column=0, sticky="e", pady=8)
        self.order_date_var = tk.StringVar()
        self.order_date_entry = Entry(main_frame, textvariable=self.order_date_var, width=40, font=(FONT_NAME, 11))
        self.order_date_entry.grid(row=5, column=1, sticky="w", padx=10, pady=8)
        setup_clipboard_menu(self.order_date_entry)
        Label(main_frame, text="(формат: ГГГГ-ММ-ДД)", font=(FONT_NAME, 9), bg=COLOR_FORM_BG, fg="gray").grid(row=6, column=1, sticky="w", padx=10)

        Label(main_frame, text="Дата выдачи *:", font=(FONT_NAME, 11), bg=COLOR_FORM_BG, width=15, anchor="e").grid(row=7, column=0, sticky="e", pady=8)
        self.delivery_date_var = tk.StringVar()
        self.delivery_date_entry = Entry(main_frame, textvariable=self.delivery_date_var, width=40, font=(FONT_NAME, 11))
        self.delivery_date_entry.grid(row=7, column=1, sticky="w", padx=10, pady=8)
        setup_clipboard_menu(self.delivery_date_entry)

        # Кнопки
        btn_frame = Frame(main_frame, bg=COLOR_FORM_BG)
        btn_frame.grid(row=10, column=0, columnspan=2, pady=30)
        Button(btn_frame, text="💾 Сохранить", command=self.save_order, bg="#28A745", fg="white", font=(FONT_NAME, 11, "bold"), width=15, height=2).pack(side="left", padx=10)
        Button(btn_frame, text="❌ Отмена", command=self.on_closing, bg="#6C757D", fg="white", font=(FONT_NAME, 11), width=15, height=2).pack(side="left", padx=10)
        if self.order:
            Button(btn_frame, text="🗑️ Удалить", command=self.confirm_delete, bg="#DC3545", fg="white", font=(FONT_NAME, 11), width=15, height=2).pack(side="left", padx=10)
        
        Label(main_frame, text="* — обязательные поля", font=(FONT_NAME, 9), bg=COLOR_FORM_BG, fg="gray").grid(row=11, column=0, columnspan=2, pady=5)

    def load_order_data(self, order):
        self.article_var.set(order['article'] or "")
        self.order_date_var.set(str(order['order_date']) if order['order_date'] else "")
        self.delivery_date_var.set(str(order['delivery_date']) if order['delivery_date'] else "")
        
        for s in (self.statuses or []):
            if s['id_status'] == order['id_status']:
                self.status_var.set(f"{s['id_status']} - {s['status_text']}"); break
        for st in (self.stores or []):
            if st['id_store'] == order['id_store']:
                self.store_var.set(f"{st['id_store']} - {st['address']}"); break

    def _parse_id_from_combo(self, value):
        if not value or ' - ' not in value: return None
        return int(value.split(' - ')[0])

    def _validate_date(self, value, field_name):
        try:
            datetime.strptime(value, '%Y-%m-%d')
            return value, None
        except ValueError:
            return None, f"Поле '{field_name}' должно быть в формате ГГГГ-ММ-ДД (например, 2026-06-02)."

    def save_order(self):
        article = self.article_var.get().strip()
        if not article: messagebox.showwarning("Ошибка", "Поле 'Артикул' обязательно."); return
        
        status_id = self._parse_id_from_combo(self.status_var.get())
        store_id = self._parse_id_from_combo(self.store_var.get())
        if not status_id or not store_id:
            messagebox.showwarning("Ошибка", "Выберите статус и адрес пункта выдачи."); return

        order_date, err = self._validate_date(self.order_date_var.get().strip(), "Дата заказа")
        if err: messagebox.showwarning("Ошибка", err); return
        delivery_date, err = self._validate_date(self.delivery_date_var.get().strip(), "Дата выдачи")
        if err: messagebox.showwarning("Ошибка", err); return

        data = {
            'article': article, 'order_date': order_date, 'delivery_date': delivery_date,
            'id_store': store_id, 'id_status': status_id
        }

        if self.order:
            ok, msg = update_order(self.order['id_order'], data)
            if ok: messagebox.showinfo("Успешно", "Заказ обновлён."); self.on_save() if self.on_save else None; self.destroy()
            else: messagebox.showerror("Ошибка", msg)
        else:
            ok, result = insert_order(data, self.parent.current_user['id_user'])
            if ok: messagebox.showinfo("Успешно", f"Заказ добавлен (ID: {result})."); self.on_save() if self.on_save else None; self.destroy()
            else: messagebox.showerror("Ошибка", msg)

    def confirm_delete(self):
        if messagebox.askyesno("Подтверждение", f"Удалить заказ №{self.order['id_order']}?\nЭто действие нельзя отменить."):
            ok, msg = delete_order_from_db(self.order['id_order'])
            if ok:
                messagebox.showinfo("Удалено", msg); self.on_delete() if self.on_delete else None; self.destroy()
            else: messagebox.showwarning("Невозможно", msg)

    def on_closing(self): self.destroy()

# ==========================================
# ГЛАВНОЕ ПРИЛОЖЕНИЕ
# ==========================================
class FurnitureApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Мебельный Магазин")
        self.geometry("1050x750")
        self.configure(bg=COLOR_MAIN_BG)
        self.default_font = font.nametofont("TkDefaultFont")
        self.default_font.configure(family=FONT_NAME, size=11)
        self.option_add("*Font", self.default_font)
        try: self.iconbitmap(os.path.join(IMAGES_DIR, "icon.ico"))
        except tk.TclError: pass
        
        self.current_user = None
        self.all_products = []
        self.all_orders = []
        self.current_screen = 'catalog' # 'catalog' or 'orders'
        self.is_edit_window_open = False

        self.container = Frame(self, bg=COLOR_MAIN_BG)
        self.container.pack(fill="both", expand=True)
        self.show_login_screen()

    def clear_screen(self):
        for widget in self.container.winfo_children(): widget.destroy()

    def _build_header(self, title_text):
        header = Frame(self.container, bg=COLOR_HEADER_BG, height=60)
        header.pack(fill="x", side="top"); header.pack_propagate(False)
        
        Label(header, text=title_text, font=(FONT_NAME, 14, "bold"), bg=COLOR_HEADER_BG).pack(side="left", padx=20, pady=15)

        # Навигация (только для Менеджера и Администратора)
        role = self.current_user['role_name']
        if role in ("Менеджер", "Администратор"):
            nav_frame = Frame(header, bg=COLOR_HEADER_BG)
            nav_frame.pack(side="left", padx=20)
            
            btn_cat_text = "Товары" if self.current_screen != 'catalog' else "  Товары  "
            btn_ord_text = "Заказы" if self.current_screen != 'orders' else "  Заказы  "
            cat_bg = COLOR_BTN_NAV if self.current_screen != 'catalog' else COLOR_BTN_NAV_ACTIVE
            ord_bg = COLOR_BTN_NAV if self.current_screen != 'orders' else COLOR_BTN_NAV_ACTIVE
            cat_fg = "#000000" if self.current_screen != 'catalog' else "#FFFFFF"
            ord_fg = "#000000" if self.current_screen != 'orders' else "#FFFFFF"

            Button(nav_frame, text=btn_cat_text, bg=cat_bg, fg=cat_fg, font=(FONT_NAME, 10, "bold"),
                   command=self.show_catalog_screen).pack(side="left", padx=2)
            Button(nav_frame, text=btn_ord_text, bg=ord_bg, fg=ord_fg, font=(FONT_NAME, 10, "bold"),
                   command=self.show_orders_screen).pack(side="left", padx=2)

        # Кнопка добавления (только для Админа)
        if role == "Администратор":
            if self.current_screen == 'catalog':
                Button(header, text="+ Добавить товар", bg=COLOR_ACCENT, fg=COLOR_TEXT_ON_ACCENT,
                       font=(FONT_NAME, 10, "bold"), command=lambda: self.open_edit_window(None)).pack(side="right", padx=(0, 5), pady=15)
            else:
                Button(header, text="+ Добавить заказ", bg=COLOR_ACCENT, fg=COLOR_TEXT_ON_ACCENT,
                       font=(FONT_NAME, 10, "bold"), command=lambda: self.open_order_edit_window(None)).pack(side="right", padx=(0, 5), pady=15)

        user_info_frame = Frame(header, bg=COLOR_HEADER_BG)
        user_info_frame.pack(side="right", padx=20, pady=15)
        Label(user_info_frame, text=f"{self.current_user['name']} ({role})",
              font=(FONT_NAME, 11, "bold"), bg=COLOR_HEADER_BG).pack(side="left", padx=(0, 15))
        Button(user_info_frame, text="Выход", bg=COLOR_ACCENT, fg=COLOR_TEXT_ON_ACCENT,
               font=(FONT_NAME, 10, "bold"), command=self.show_login_screen).pack(side="left")

    def show_login_screen(self):
        self.clear_screen(); self.current_user = None; self.title("Авторизация")
        frame = Frame(self.container, bg=COLOR_MAIN_BG, padx=50, pady=30)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        logo_path = os.path.join(IMAGES_DIR, "icon.jpg")
        try:
            if os.path.exists(logo_path):
                img = Image.open(logo_path); img.thumbnail((250, 120), Image.Resampling.LANCZOS)
                self.logo_img = ImageTk.PhotoImage(img)
                Label(frame, image=self.logo_img, bg=COLOR_MAIN_BG).pack(pady=(0, 20))
            else: raise FileNotFoundError
        except Exception:
            Label(frame, text="МЕБЕЛЬНЫЙ МАГАЗИН", bg=COLOR_MAIN_BG, fg=COLOR_ACCENT, font=(FONT_NAME, 18, "bold")).pack(pady=(0, 20))

        Label(frame, text="Вход в систему", font=(FONT_NAME, 16, "bold"), bg=COLOR_MAIN_BG).pack(pady=10)
        self.login_var = tk.StringVar(); self.password_var = tk.StringVar()
        Label(frame, text="Логин:", bg=COLOR_MAIN_BG, anchor="w").pack(fill="x", pady=(10, 0))
        login_entry = Entry(frame, textvariable=self.login_var, width=30, font=(FONT_NAME, 12))
        login_entry.pack(fill="x", pady=5); setup_clipboard_menu(login_entry)
        Label(frame, text="Пароль:", bg=COLOR_MAIN_BG, anchor="w").pack(fill="x", pady=(10, 0))
        password_entry = Entry(frame, textvariable=self.password_var, show="*", width=30, font=(FONT_NAME, 12))
        password_entry.pack(fill="x", pady=5); setup_clipboard_menu(password_entry)

        Button(frame, text="Войти", bg=COLOR_ACCENT, fg=COLOR_TEXT_ON_ACCENT,
               font=(FONT_NAME, 12, "bold"), command=self.handle_login).pack(fill="x", pady=(20, 10))
        Button(frame, text="Войти как Гость", bg="#E0E0E0", fg="#000000",
               font=(FONT_NAME, 11), command=self.handle_guest_login).pack(fill="x")

    def handle_login(self):
        login = self.login_var.get().strip(); password = self.password_var.get().strip()
        if not login or not password:
            messagebox.showwarning("Ошибка входа", "Введите логин и пароль."); return
        conn = get_db_connection()
        if not conn: return
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT u.id_user, u.name, r.name as role_name FROM users u JOIN roles r ON u.id_role = r.id_role WHERE u.login = %s AND u.password = %s", (login, password))
                user = cursor.fetchone()
        except pymysql.Error as e: messagebox.showerror("Ошибка", str(e)); return
        finally: conn.close()
        if user: self.current_user = user; self.current_screen = 'catalog'; self.show_catalog_screen()
        else: messagebox.showerror("Ошибка входа", "Неверный логин или пароль.")

    def handle_guest_login(self):
        self.current_user = {"id_user": 0, "name": "Гость", "role_name": "Гость"}
        self.current_screen = 'catalog'; self.show_catalog_screen()

    # --- КАТАЛОГ ---
    def show_catalog_screen(self):
        self.current_screen = 'catalog'
        self.clear_screen()
        self._build_header("Список товаров")
        
        self.search_var = tk.StringVar(); self.sort_var = tk.StringVar(value="Без сортировки"); self.filter_var = tk.StringVar(value="Все диапазоны")
        role = self.current_user['role_name']
        
        if role in ("Менеджер", "Администратор"):
            control_frame = Frame(self.container, bg="#F5F5F5")
            control_frame.pack(fill="x", padx=20, pady=(15, 10))
            search_frame = Frame(control_frame, bg="#F5F5F5")
            search_frame.pack(side="left", fill="x", expand=True, padx=(0, 10))
            Label(search_frame, text="Поиск:", bg="#F5F5F5").pack(side="left")
            search_entry = Entry(search_frame, textvariable=self.search_var, width=30)
            search_entry.pack(side="left", padx=5, fill="x", expand=True)
            search_entry.bind("<KeyRelease>", lambda e: self.apply_filters())
            
            sort_frame = Frame(control_frame, bg="#F5F5F5")
            sort_frame.pack(side="left", padx=10)
            Label(sort_frame, text="Сортировка:", bg="#F5F5F5").pack(side="left")
            sort_combo = ttk.Combobox(sort_frame, textvariable=self.sort_var, width=22, state="readonly")
            sort_combo['values'] = ("Без сортировки", "Цена: по возрастанию", "Цена: по убыванию", "Количество: по возрастанию", "Количество: по убыванию")
            sort_combo.pack(side="left", padx=5); sort_combo.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())
            
            filter_frame = Frame(control_frame, bg="#F5F5F5")
            filter_frame.pack(side="left", padx=10)
            Label(filter_frame, text="Скидка:", bg="#F5F5F5").pack(side="left")
            filter_combo = ttk.Combobox(filter_frame, textvariable=self.filter_var, width=15, state="readonly")
            filter_combo['values'] = ("Все диапазоны", "0-10,99%", "11-14,99%", "15% и более")
            filter_combo.pack(side="left", padx=5); filter_combo.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

        content_frame = Frame(self.container, bg=COLOR_MAIN_BG)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        self.scroll_frame = ScrollableFrame(content_frame, bg=COLOR_MAIN_BG)
        self.scroll_frame.pack(fill="both", expand=True)

        self.all_products = fetch_all_products()
        if self.all_products is None:
            Label(self.scroll_frame.scrollable_frame, text="Не удалось загрузить товары.", font=(FONT_NAME, 12), bg=COLOR_MAIN_BG, fg="red").pack(pady=50)
            return
        self.apply_filters()

    def apply_filters(self):
        products = self.all_products[:]
        if self.current_user['role_name'] in ("Менеджер", "Администратор"):
            query = self.search_var.get().strip().lower()
            if query:
                filtered = []
                for p in products:
                    searchable = " ".join([str(p.get('name') or ''), str(p.get('article') or ''), str(p.get('description') or ''), str(p.get('category_name') or ''), str(p.get('manufacturer_name') or ''), str(p.get('supplier_name') or '')]).lower()
                    if query in searchable: filtered.append(p)
                products = filtered
            filter_val = self.filter_var.get()
            if filter_val == "0-10,99%": products = [p for p in products if (p.get('discount_percent') or 0) < 0.11]
            elif filter_val == "11-14,99%": products = [p for p in products if 0.11 <= (p.get('discount_percent') or 0) < 0.15]
            elif filter_val == "15% и более": products = [p for p in products if (p.get('discount_percent') or 0) >= 0.15]
            
            sort_val = self.sort_var.get()
            if sort_val == "Цена: по возрастанию": products.sort(key=lambda p: float(p.get('price') or 0))
            elif sort_val == "Цена: по убыванию": products.sort(key=lambda p: float(p.get('price') or 0), reverse=True)
            elif sort_val == "Количество: по возрастанию": products.sort(key=lambda p: float(p.get('quantity') or 0))
            elif sort_val == "Количество: по убыванию": products.sort(key=lambda p: float(p.get('quantity') or 0), reverse=True)
        self.update_catalog_display(products)

    def update_catalog_display(self, products):
        for widget in self.scroll_frame.scrollable_frame.winfo_children(): widget.destroy()
        if not products:
            Label(self.scroll_frame.scrollable_frame, text="Товары не найдены.", font=(FONT_NAME, 12), bg=COLOR_MAIN_BG, fg="gray").pack(pady=50); return
        for product in products: self.render_product_card(self.scroll_frame.scrollable_frame, product)

    def render_product_card(self, parent, product):
        quantity = float(product['quantity'] or 0); discount = float(product['discount_percent'] or 0)
        bg_color = COLOR_MAIN_BG; fg_color = "#000000"
        if quantity <= 0: bg_color = COLOR_OUT_OF_STOCK_BG
        elif discount > 0.15: bg_color = COLOR_DISCOUNT_BG; fg_color = "#FFFFFF"

        card = Frame(parent, bg=bg_color, highlightbackground="#CCCCCC", highlightthickness=1)
        card.pack(fill="x", pady=5, padx=5)
        
        if self.current_user['role_name'] == "Администратор":
            card.configure(cursor="hand2")
            card.bind("<Button-1>", lambda e, p=product: self.open_edit_window(p))
            card.bind("<Enter>", lambda e, c=card: c.configure(highlightbackground=COLOR_ACCENT, highlightthickness=2))
            card.bind("<Leave>", lambda e, c=card: c.configure(highlightbackground="#CCCCCC", highlightthickness=1))

        photo_filename = product['photo_file'] or 'picture.png'
        img = load_image(os.path.join(IMAGES_DIR, photo_filename), 80, 80)
        if img:
            Label(card, image=img, bg=bg_color).pack(side="left", padx=10, pady=10)
            if not hasattr(card, '_images'): card._images = []
            card._images.append(img)
        else:
            Label(card, text="Нет фото", width=10, height=4, bg="#EEEEEE", fg="#888888").pack(side="left", padx=10, pady=10)

        info_frame = Frame(card, bg=bg_color)
        info_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        Label(info_frame, text=product['name'], font=(FONT_NAME, 12, "bold"), bg=bg_color, fg=fg_color, anchor="w", justify="left").pack(fill="x")
        details_frame = Frame(info_frame, bg=bg_color); details_frame.pack(fill="x", pady=5)
        left_col = Frame(details_frame, bg=bg_color); left_col.pack(side="left")
        right_col = Frame(details_frame, bg=bg_color); right_col.pack(side="left", padx=30)
        for i, text in enumerate([f"Категория: {product['category_name'] or '—'}", f"Производитель: {product['manufacturer_name'] or '—'}", f"Поставщик: {product['supplier_name'] or '—'}", f"Артикул: {product['article']}", f"Ед. изм.: {product['unit_name']}", f"На складе: {quantity} шт."]):
            Label(left_col if i < 3 else right_col, text=text, font=(FONT_NAME, 10), bg=bg_color, fg=fg_color, anchor="w").pack(anchor="w")

        desc = (product['description'] or "Описание отсутствует")
        if len(desc) > 80: desc = desc[:80] + "..."
        Label(info_frame, text=f"Описание: {desc}", font=(FONT_NAME, 9, "italic"), bg=bg_color, fg=fg_color, anchor="w", justify="left").pack(fill="x", pady=(5, 0))

        price_frame = Frame(card, bg=bg_color, width=150)
        price_frame.pack(side="right", fill="y", padx=10, pady=10); price_frame.pack_propagate(False)
        if discount > 0:
            final_price = float(product['price']) * (1 - discount)
            Label(price_frame, text=f"{float(product['price']):.2f} руб.", font=font.Font(family=FONT_NAME, size=11, overstrike=True), bg=bg_color, fg="#FF0000", anchor="e").pack(side="top", fill="x")
            Label(price_frame, text=f"{final_price:.2f} руб.", font=(FONT_NAME, 12, "bold"), bg=bg_color, fg="#000000" if bg_color != COLOR_DISCOUNT_BG else "#FFFFFF", anchor="e").pack(side="top", fill="x")
            Label(price_frame, text=f"-{int(discount * 100)}%", font=(FONT_NAME, 10, "bold"), bg="#FF4500", fg="#FFFFFF", anchor="center").pack(side="top", fill="x", pady=(5, 0))
        else:
            Label(price_frame, text=f"{float(product['price']):.2f} руб.", font=(FONT_NAME, 12, "bold"), bg=bg_color, fg=fg_color, anchor="e").pack(side="top", fill="x", pady=15)

    def open_edit_window(self, product):
        if self.current_user['role_name'] != "Администратор": return
        if self.is_edit_window_open:
            messagebox.showwarning("Внимание", "Окно редактирования уже открыто."); return
        self.is_edit_window_open = True
        ProductEditWindow(self, product, on_save=self.refresh_catalog, on_delete=self.refresh_catalog)

    def _on_edit_window_closed(self): self.is_edit_window_open = False
    def refresh_catalog(self): self.all_products = fetch_all_products() or []; self.apply_filters(); self._on_edit_window_closed()

    # --- ЗАКАЗЫ ---
    def show_orders_screen(self):
        self.current_screen = 'orders'
        self.clear_screen()
        self._build_header("Список заказов")

        content_frame = Frame(self.container, bg=COLOR_MAIN_BG)
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Настройка колонок (пропорции)
        self.col_weights = [1, 3, 2, 2, 4, 2, 1]
        col_names = ["ID", "Артикул", "Дата заказа", "Дата выдачи", "Адрес ПВЗ", "Статус", "Код"]

        # ОДИН общий контейнер для таблицы (заголовок + данные в одной сетке grid)
        self.scroll_frame = ScrollableFrame(content_frame, bg=COLOR_MAIN_BG)
        self.scroll_frame.pack(fill="both", expand=True)

        # Настраиваем колонки ОДИН РАЗ для общего контейнера
        for i, weight in enumerate(self.col_weights):
            self.scroll_frame.scrollable_frame.columnconfigure(i, weight=weight, minsize=50)

        # Загружаем заказы
        self.all_orders = fetch_all_orders()
        if self.all_orders is None:
            Label(self.scroll_frame.scrollable_frame, text="Не удалось загрузить заказы.", 
                  font=(FONT_NAME, 12), bg=COLOR_MAIN_BG, fg="red").pack(pady=50)
            return
        
        if not self.all_orders:
            Label(self.scroll_frame.scrollable_frame, text="Заказов пока нет.", 
                  font=(FONT_NAME, 12), bg=COLOR_MAIN_BG, fg="gray").pack(pady=50)
            return

        self.update_orders_display(self.all_orders, col_names)

    def update_orders_display(self, orders, col_names):
        for widget in self.scroll_frame.scrollable_frame.winfo_children(): 
            widget.destroy()
        
        # СТРОКА 0: Заголовок таблицы (в той же сетке grid, что и данные)
        for i, name in enumerate(col_names):
            Label(self.scroll_frame.scrollable_frame, text=name, 
                  font=(FONT_NAME, 10, "bold"), 
                  bg=COLOR_HEADER_BG, fg="#000000", 
                  anchor="center", relief="ridge", bd=1,
                  padx=5, pady=5).grid(row=0, column=i, sticky="ew")

        # СТРОКИ 1+: Данные заказов
        for idx, order in enumerate(orders):
            row = idx + 1  # +1 потому что строка 0 — заголовок
            
            # Чередование фона строк
            bg = "#F0F8FF" if idx % 2 == 0 else COLOR_MAIN_BG
            
            # Цвет статуса
            status = order['status_text']
            if status == 'Завершенный':
                status_fg = "#008000"
            elif status == 'Новый':
                status_fg = "#0000FF"
            else:
                status_fg = "#000000"

            values = [
                str(order['id_order']),
                order['article'],
                str(order['order_date']),
                str(order['delivery_date']),
                order['address'],
                order['status_text'],
                str(order['delivery_code'])
            ]

            # Сохраняем ссылки на ячейки строки для подсветки
            row_cells = []
            for i, val in enumerate(values):
                cell_fg = status_fg if i == 5 else "#000000"
                font_style = (FONT_NAME, 9, "bold") if i == 0 else (FONT_NAME, 9)
                
                # Обрезаем длинные значения
                display_val = val
                if len(display_val) > 30 and i == 1:  # Артикул
                    display_val = display_val[:27] + "..."
                elif len(display_val) > 45 and i == 4:  # Адрес
                    display_val = display_val[:42] + "..."
                
                cell = Label(self.scroll_frame.scrollable_frame, 
                            text=display_val, font=font_style, 
                            bg=bg, fg=cell_fg, 
                            anchor="w", padx=5, pady=3,
                            relief="ridge", bd=1)
                cell.grid(row=row, column=i, sticky="ew", padx=0, pady=0)
                row_cells.append(cell)

            # Кликабельность для администратора
            if self.current_user['role_name'] == "Администратор":
                def highlight(cells, event):
                    for c in cells:
                        c.configure(bg="#E0E0FF")
                def unhighlight(cells, event, original_bg=bg):
                    for c in cells:
                        c.configure(bg=original_bg)
                def open_order(event, o=order):
                    self.open_order_edit_window(o)
                
                for cell in row_cells:
                    cell.configure(cursor="hand2")
                    cell.bind("<Enter>", lambda e, cells=row_cells: highlight(cells, e))
                    cell.bind("<Leave>", lambda e, cells=row_cells: unhighlight(cells, e))
                    cell.bind("<Button-1>", open_order)


    def open_order_edit_window(self, order):
        if self.current_user['role_name'] != "Администратор":
            messagebox.showinfo("Доступ запрещен", "Редактировать заказы может только администратор."); return
        if self.is_edit_window_open:
            messagebox.showwarning("Внимание", "Окно редактирования уже открыто."); return
        self.is_edit_window_open = True
        OrderEditWindow(self, order, on_save=self.refresh_orders, on_delete=self.refresh_orders)

    def refresh_orders(self):
        self.all_orders = fetch_all_orders() or []
        self.update_orders_display(self.all_orders)
        self._on_edit_window_closed()

# Патчим destroy для окна заказа тоже
_original_destroy_order = OrderEditWindow.destroy
def _patched_destroy_order(self):
    if hasattr(self, 'parent') and hasattr(self.parent, '_on_edit_window_closed'):
        self.parent._on_edit_window_closed()
    _original_destroy_order(self)
OrderEditWindow.destroy = _patched_destroy_order

# Патчим destroy для окна товара (на всякий случай)
_original_destroy_prod = ProductEditWindow.destroy
def _patched_destroy_prod(self):
    if hasattr(self, 'parent') and hasattr(self.parent, '_on_edit_window_closed'):
        self.parent._on_edit_window_closed()
    _original_destroy_prod(self)
ProductEditWindow.destroy = _patched_destroy_prod

# ==========================================
# ЗАПУСК
# ==========================================
if __name__ == "__main__":
    os.makedirs(IMAGES_DIR, exist_ok=True)
    app = FurnitureApp()
    app.mainloop()