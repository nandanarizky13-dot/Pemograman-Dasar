import customtkinter as ctk
from tkinter import messagebox, ttk
import tkinter as tk
from PIL import Image, ImageTk
import os 
import sys 
import datetime 
import random 

# Configuration
ctk.set_appearance_mode("dark") 
ctk.set_default_color_theme("blue")

if getattr(sys, 'frozen', False):
    APP_DIR = sys._MEIPASS
else:
    APP_DIR = os.path.dirname(os.path.abspath(__file__))

IMG_SOURCE = os.path.join(APP_DIR, "image.jpg")

# Visual Constants
CORNER_BLEND = "#24426b" 
PRIMARY_BTN = "#00BFFF" 
PRIMARY_BTN_HOVER = "#87CEFA" 

# Animation Constants
SPEED_INTRO_TEXT = 2.5 
SPEED_INTRO_BTN = 6     
SPEED_MENU = 12      
SPEED_HOME = 8

class TrainCard(ctk.CTkFrame):
    def __init__(self, master, name, route, details, theme):
        super().__init__(master, fg_color="transparent", corner_radius=15) 
        self.expanded = False
        
        self.btn = ctk.CTkButton(
            self, text=f"  {name}", font=("Segoe UI", 16, "bold"), anchor="w", height=60,
            fg_color=theme, hover_color=theme, 
            corner_radius=15, border_width=1, border_color="#555",
            command=self.on_toggle
        )
        self.btn.pack(fill="x")
        
        self.indicator = ctk.CTkLabel(self.btn, text="▼", font=("Arial", 14), text_color="white", fg_color="transparent")
        self.indicator.place(relx=0.95, rely=0.5, anchor="center")
        
        self.container = ctk.CTkFrame(self, fg_color="#222", corner_radius=15, border_width=1, border_color="#444")
        
        ctk.CTkLabel(self.container, text="Rute Perjalanan:", font=("Segoe UI", 12, "bold"), text_color="#aaaaaa", anchor="w").pack(fill="x", padx=20, pady=(15, 0))
        ctk.CTkLabel(self.container, text=route, font=("Segoe UI", 14), text_color="white", anchor="w", justify="left").pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(self.container, text="Info Tambahan:", font=("Segoe UI", 12, "bold"), text_color="#aaaaaa", anchor="w").pack(fill="x", padx=20, pady=(5, 0))
        ctk.CTkLabel(self.container, text=details, font=("Segoe UI", 13), text_color="#dddddd", anchor="w", justify="left").pack(fill="x", padx=20, pady=(0, 20))

    def on_toggle(self):
        if self.expanded:
            self.container.pack_forget()
            self.indicator.configure(text="▼")
        else:
            self.container.pack(fill="x", pady=(5, 0)) 
            self.indicator.configure(text="▲")
        self.expanded = not self.expanded


class CommuterJatimApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("KCI East Java")
        self.geometry("1000x650")
        self.minsize(900, 600)
        self.resizable(True, True) 

        self.active_frame = None     
        self.canvas_window_id = None       
        self.bg_img_ref = None 
        self.tk_img_ref = None 
        self.ui_buttons = {} 
        self.animating = False 

        self.main_canvas = tk.Canvas(self, highlightthickness=0, bg="#1a1a1a")
        self.main_canvas.pack(fill="both", expand=True)

        self.load_resources()
        self.bind("<Configure>", self.on_resize)
        self.init_landing()

    def load_resources(self):
        try:
            if os.path.exists(IMG_SOURCE):
                self.bg_img_ref = Image.open(IMG_SOURCE)
        except Exception:
            pass

    def on_resize(self, event):
        if event.widget == self:
            w, h = event.width, event.height
            cx = w / 2
            
            if self.bg_img_ref:
                resized = self.bg_img_ref.resize((w, h), Image.LANCZOS)
                self.tk_img_ref = ImageTk.PhotoImage(resized)
                self.main_canvas.delete("bg_layer") 
                self.main_canvas.create_image(0, 0, image=self.tk_img_ref, anchor="nw", tags="bg_layer")
                self.main_canvas.tag_lower("bg_layer") 

            if self.animating: return

            self.main_canvas.coords("txt_title", cx, h * 0.33) 
            self.main_canvas.coords("txt_subtitle", cx, h * 0.43) 
            
            if "btn_start" in self.ui_buttons:
                self.update_btn_pos("btn_start", cx, h * 0.55) 

            self.main_canvas.coords("home_head", cx, h * 0.15)
            self.main_canvas.coords("home_sub", cx, h * 0.22)

            base_y = h * 0.35
            gap = 90
            tags = ["nav_book", "nav_info", "nav_about", "nav_quit"]
            for i, tag in enumerate(tags):
                if tag in self.ui_buttons:
                    self.update_btn_pos(tag, cx, base_y + (i * gap))

    def render_btn(self, x, y, label, tag, color, hover, cmd, w=380, h=75, fsize=20):
        line = self.main_canvas.create_line(
            x - (w/2) + (h/2), y, x + (w/2) - (h/2), y, 
            width=h, fill=color, capstyle=tk.ROUND, tags=(tag, f"{tag}_bg")
        )
        text = self.main_canvas.create_text(
            x, y, text=label, fill="white", 
            font=("Segoe UI", fsize, "bold"), tags=(tag, f"{tag}_txt")
        )
        
        self.ui_buttons[tag] = {
            "bg": line, "txt": text, "base_col": color, "hover_col": hover,
            "cmd": cmd, "w": w, "h": h 
        }
        
        self.main_canvas.tag_bind(tag, "<Enter>", lambda e: self.main_canvas.itemconfig(line, fill=hover))
        self.main_canvas.tag_bind(tag, "<Leave>", lambda e: self.main_canvas.itemconfig(line, fill=color))
        self.main_canvas.tag_bind(tag, "<Button-1>", lambda e: cmd())

    def update_btn_pos(self, tag, nx, ny):
        data = self.ui_buttons[tag]
        w, h = data["w"], data["h"]
        self.main_canvas.coords(data["bg"], nx - (w/2) + (h/2), ny, nx + (w/2) - (h/2), ny)
        self.main_canvas.coords(data["txt"], nx, ny)

    def wipe_scene(self):
        self.animating = False 
        if self.active_frame:
            for child in self.active_frame.winfo_children(): child.destroy()
            self.active_frame.destroy()
            self.active_frame = None
            self.canvas_window_id = None 
            
        for t in ["txt_title", "txt_subtitle", "home_head", "home_sub"]:
            self.main_canvas.delete(t)
        
        for t in list(self.ui_buttons.keys()):
            self.main_canvas.delete(t) 
            self.main_canvas.delete(f"{t}_bg")
            self.main_canvas.delete(f"{t}_txt")
        self.ui_buttons.clear()
        
    def navigate(self, frame_obj, animate=True):
        self.wipe_scene()
        self.active_frame = frame_obj
        w, h = self.winfo_width(), self.winfo_height()
        target_y = h / 2
        start_y = h * 0.7 if animate else target_y
        
        self.canvas_window_id = self.main_canvas.create_window(w / 2, start_y, window=frame_obj, anchor="center")
        
        if animate:
            self.animating = True
            self.slide_anim(self.canvas_window_id, start_y, target_y)

    def slide_anim(self, item, curr, target):
        step = SPEED_MENU 
        if abs(curr - target) > step: 
            curr = curr - step if curr > target else curr + step
            self.main_canvas.coords(item, self.winfo_width()/2, curr)
            self.after(5, lambda: self.slide_anim(item, curr, target))
        else:
            self.main_canvas.coords(item, self.winfo_width()/2, target)
            self.animating = False 

    def init_landing(self):
        self.wipe_scene()
        w, h = self.winfo_width(), self.winfo_height()
        self.animating = True 

        y_start = -150     
        y_end = h * 0.33 
        
        self.main_canvas.create_text(w/2, y_start, text="KCI EAST JAVA", font=("Segoe UI", 84, "bold"), fill="white", tags="txt_title")
        self.main_canvas.create_text(w/2, y_start + 90, text='"Your Reliable Travel Companion"', font=("Segoe UI", 24, "italic"), fill="#dddddd", tags="txt_subtitle")
        
        self.anim_text("txt_title", y_start, y_end, SPEED_INTRO_TEXT)
        self.anim_text("txt_subtitle", y_start + 90, y_end + 90, SPEED_INTRO_TEXT)

        final_btn_y = h * 0.55
        start_btn_y = h + 150 

        # FIX: Panggil render_btn, bukan draw_pill_button
        self.render_btn(w/2, start_btn_y, "M U L A I   P E R J A L A N A N", "btn_start", PRIMARY_BTN, PRIMARY_BTN_HOVER, self.init_login, 575, 92, 24)
        self.after(200, lambda: self.anim_btn("btn_start", start_btn_y, final_btn_y, SPEED_INTRO_BTN))

    def anim_text(self, tag, curr, dest, spd):
        direction = 1 if dest > curr else -1
        if abs(curr - dest) < spd:
            self.main_canvas.coords(tag, self.winfo_width()/2, dest) 
            return
        curr += (spd * direction)
        self.main_canvas.coords(tag, self.winfo_width()/2, curr)
        self.after(10, lambda: self.anim_text(tag, curr, dest, spd))

    def anim_btn(self, tag, curr, dest, spd):
        direction = 1 if dest > curr else -1
        if abs(curr - dest) < spd:
             self.update_btn_pos(tag, self.winfo_width()/2, dest) 
             self.animating = False 
             return
        curr += (spd * direction)
        self.update_btn_pos(tag, self.winfo_width()/2, curr)
        self.after(10, lambda: self.anim_btn(tag, curr, dest, spd))

    def init_login(self):
        frm = ctk.CTkFrame(self.main_canvas, width=500, height=600, corner_radius=25, border_width=1, border_color="#555", bg_color=CORNER_BLEND)
        frm.configure(fg_color="#1a1a1a")
        frm.pack_propagate(False) 
        
        ctk.CTkLabel(frm, text="👤", font=("Segoe UI", 70)).pack(pady=(50, 10))
        ctk.CTkLabel(frm, text="Selamat Datang", font=("Segoe UI", 32, "bold"), text_color="white").pack(pady=5)
        ctk.CTkLabel(frm, text="Silakan masuk untuk melanjutkan", font=("Segoe UI", 16), text_color="gray").pack(pady=(0, 40))

        self.inp_user = ctk.CTkEntry(frm, placeholder_text="Username", width=400, height=55, corner_radius=15, font=("Segoe UI", 16))
        self.inp_user.pack(pady=15)
        self.inp_pass = ctk.CTkEntry(frm, placeholder_text="Password", width=400, height=55, corner_radius=15, show="*", font=("Segoe UI", 16))
        self.inp_pass.pack(pady=15)

        self.txt_err = ctk.CTkLabel(frm, text="", text_color="#FF5555", font=("Segoe UI", 13, "bold"))
        self.txt_err.pack(pady=(10, 5))

        self.btn_auth = ctk.CTkButton(frm, text="Masuk Aplikasi", width=400, height=55, corner_radius=25, fg_color=PRIMARY_BTN, hover_color=PRIMARY_BTN_HOVER, font=("Segoe UI", 18, "bold"), command=self.do_auth)
        self.btn_auth.pack(pady=(5, 50))

        self.navigate(frm)

    def do_auth(self):
        u, p = self.inp_user.get().strip(), self.inp_pass.get().strip()
        if len(u) < 1 or len(p) < 1:
            self.txt_err.configure(text="Username & Password wajib diisi!")
            return
        self.txt_err.configure(text="") 
        self.btn_auth.configure(text="Memverifikasi...", state="disabled")
        self.after(1000, self.exit_login_anim)

    def exit_login_anim(self):
        w, h = self.winfo_width(), self.winfo_height()
        self.slide_out(self.canvas_window_id, h / 2, -400, self.init_home)

    def slide_out(self, item, curr, dest, cb):
        if curr > dest:
            curr -= SPEED_MENU 
            self.main_canvas.coords(item, self.winfo_width()/2, curr)
            self.after(5, lambda: self.slide_out(item, curr, dest, cb))
        else:
            cb()

    def init_home(self):
        self.wipe_scene()
        w, h = self.winfo_width(), self.winfo_height()
        self.animating = True 
        
        ty_start, ty_end = h * 0.10, h * 0.15
        self.main_canvas.create_text(w/2, ty_start, text="KCI EAST JAVA", font=("Segoe UI", 48, "bold"), fill="white", tags="home_head")
        self.main_canvas.create_text(w/2, ty_start + 50, text="Your Reliable Travel Companion", font=("Segoe UI", 16), fill="#dddddd", tags="home_sub")

        self.anim_element("home_head", ty_start, ty_end)
        self.anim_element("home_sub", ty_start + 50, ty_end + 50)

        base_y = h * 0.35
        gap = 90
        off_y = h + 100 

        # FIX: Panggil render_btn, bukan draw_pill_button
        self.render_btn(w/2, off_y, "📅  Cari Jadwal & Pesan", "nav_book", "#1f6aa5", "#144870", self.init_booking)
        self.render_btn(w/2, off_y, "🚆  Info Kereta Lokal", "nav_info", "#2d8a68", "#1e5c45", self.init_schedule)
        self.render_btn(w/2, off_y, "ℹ️  Tentang Aplikasi", "nav_about", "#5c5c5c", "#333333", self.init_about)
        self.render_btn(w/2, off_y, "🚪  Keluar", "nav_quit", "#c42b1c", "#8a1f15", self.init_landing) 

        self.stagger_btns("nav_book", off_y, base_y, 0)
        self.stagger_btns("nav_info", off_y, base_y + gap, 100)
        self.stagger_btns("nav_about", off_y, base_y + (gap*2), 200)
        self.stagger_btns("nav_quit", off_y, base_y + (gap*3), 300)

    def anim_element(self, tag, curr, dest):
        step = SPEED_HOME 
        if curr < dest:
            curr += step
            self.main_canvas.coords(tag, self.winfo_width()/2, curr)
            self.after(5, lambda: self.anim_element(tag, curr, dest))
        else:
            self.main_canvas.coords(tag, self.winfo_width()/2, dest)

    def stagger_btns(self, tag, curr, dest, dly):
        if dly > 0:
            self.after(dly, lambda: self.stagger_btns(tag, curr, dest, 0))
            return
        step = SPEED_HOME + 2 
        if curr > dest:
            curr -= step
            self.update_btn_pos(tag, self.winfo_width()/2, curr)
            self.after(5, lambda: self.stagger_btns(tag, curr, dest, 0))
        else:
            self.update_btn_pos(tag, self.winfo_width()/2, dest)
            if tag == "nav_quit": self.animating = False 

    def init_booking(self):
        frm = ctk.CTkFrame(self.main_canvas, width=700, corner_radius=25, border_width=1, border_color="#555", bg_color=CORNER_BLEND)
        frm.configure(fg_color="#1a1a1a")
        
        hdr = ctk.CTkFrame(frm, fg_color="transparent")
        hdr.pack(fill="x", pady=(20, 10), padx=30)
        ctk.CTkLabel(hdr, text="Pemesanan Tiket", font=("Segoe UI", 24, "bold"), text_color="white").pack(side="left")
        ctk.CTkLabel(hdr, text="Commuter Line", font=("Segoe UI", 14), text_color="#1f6aa5").pack(side="right", pady=5)

        body = ctk.CTkFrame(frm, fg_color="transparent")
        body.pack(fill="x", padx=30, pady=10)
        
        locs = ["Surabaya Kota", "Surabaya Gubeng", "Wonokromo", "Sidoarjo", "Malang", "Blitar", "Kertosono", "Jombang", "Kediri", "Mojokerto", "Bojonegoro", "Pasuruan"]
        locs.sort() 

        ctk.CTkLabel(body, text="Stasiun Asal", font=("Segoe UI", 12), text_color="gray").grid(row=0, column=0, sticky="w", padx=5)
        ctk.CTkLabel(body, text="Stasiun Tujuan", font=("Segoe UI", 12), text_color="gray").grid(row=0, column=2, sticky="w", padx=5)

        self.cb_orig = ctk.CTkComboBox(body, values=locs, width=220, height=40, corner_radius=10, state="readonly")
        self.cb_orig.grid(row=1, column=0, pady=(5, 20))
        self.cb_orig.set("Surabaya Kota")

        def swap():
            a, b = self.cb_orig.get(), self.cb_dest.get()
            self.cb_orig.set(b); self.cb_dest.set(a)
            
        ctk.CTkButton(body, text="⇄", width=40, height=40, corner_radius=20, fg_color="#333", hover_color="#555", command=swap).grid(row=1, column=1, padx=10, pady=(5, 20))

        self.cb_dest = ctk.CTkComboBox(body, values=locs, width=220, height=40, corner_radius=10, state="readonly")
        self.cb_dest.grid(row=1, column=2, pady=(5, 20))
        self.cb_dest.set("Malang")

        ctk.CTkLabel(body, text="Tanggal Perjalanan", font=("Segoe UI", 12), text_color="gray").grid(row=2, column=0, sticky="w", padx=5)
        ctk.CTkLabel(body, text="Jumlah Penumpang", font=("Segoe UI", 12), text_color="gray").grid(row=2, column=2, sticky="w", padx=5)

        dt_frm = ctk.CTkFrame(body, fg_color="transparent")
        dt_frm.grid(row=3, column=0, sticky="w")
        
        now = datetime.datetime.now()
        days = [str(i) for i in range(1, 32)]
        months = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
        
        self.cb_day = ctk.CTkComboBox(dt_frm, values=days, width=70, height=40, corner_radius=10, state="readonly")
        self.cb_day.pack(side="left", padx=(0, 5))
        self.cb_day.set(str(now.day))
        
        self.cb_month = ctk.CTkComboBox(dt_frm, values=months, width=90, height=40, corner_radius=10, state="readonly")
        self.cb_month.pack(side="left")
        self.cb_month.set(months[now.month-1]) 

        pass_frm = ctk.CTkFrame(body, fg_color="#2b2b2b", corner_radius=10, width=220, height=40)
        pass_frm.grid(row=3, column=2, sticky="ew")
        pass_frm.pack_propagate(False) 
        
        self.p_count = 1
        self.lbl_p = ctk.CTkLabel(pass_frm, text=f"{self.p_count} Orang", font=("Segoe UI", 14, "bold"))
        self.lbl_p.pack(side="left", expand=True)

        def mod_pass(v):
            self.p_count += v
            if self.p_count < 1: self.p_count = 1
            if self.p_count > 10: self.p_count = 10
            self.lbl_p.configure(text=f"{self.p_count} Orang")

        ctk.CTkButton(pass_frm, text="-", width=30, height=30, fg_color="transparent", hover_color="#444", command=lambda: mod_pass(-1)).pack(side="left", padx=2)
        ctk.CTkButton(pass_frm, text="+", width=30, height=30, fg_color="transparent", hover_color="#444", command=lambda: mod_pass(1)).pack(side="right", padx=2)

        act_frm = ctk.CTkFrame(frm, fg_color="transparent")
        act_frm.pack(fill="x", pady=30)
        
        self.btn_search = ctk.CTkButton(act_frm, text="Cari Jadwal", width=200, height=45, corner_radius=22, font=("Segoe UI", 14, "bold"), fg_color=PRIMARY_BTN, hover_color=PRIMARY_BTN_HOVER, command=self.do_search)
        self.btn_search.pack(side="right", padx=30)
        
        ctk.CTkButton(act_frm, text="Batal", width=120, height=45, corner_radius=22, font=("Segoe UI", 14), fg_color="transparent", border_width=1, border_color="gray", command=self.init_home).pack(side="right")

        self.navigate(frm)

    def do_search(self):
        orig, dest = self.cb_orig.get(), self.cb_dest.get()
        dt = f"{self.cb_day.get()} {self.cb_month.get()} 2025"
        
        if orig == dest:
            messagebox.showwarning("Rute Invalid", "Stasiun asal dan tujuan tidak boleh sama.")
            return

        self.btn_search.configure(text="Sedang Mencari...", state="disabled")
        self.pb = ctk.CTkProgressBar(self.active_frame, width=400, height=10, mode="indeterminate")
        self.pb.pack(pady=10)
        self.pb.start()
        self.after(1500, lambda: self.show_result(orig, dest, dt, self.p_count))

    def show_result(self, orig, dest, dt, count):
        self.pb.stop()
        res_win = ctk.CTkFrame(self.main_canvas, width=600, corner_radius=25, border_width=2, border_color="#1f6aa5", bg_color=CORNER_BLEND)
        res_win.configure(fg_color="#1a1a1a")

        base, dist = 8000, random.choice([0, 2000, 4000, 5000])
        total = (base + dist) * count
        code = f"KCI-{random.randint(1000,9999)}-{random.choice(['A','B','C'])}"

        paper = ctk.CTkFrame(res_win, fg_color="#F5F5F5", corner_radius=15)
        paper.pack(fill="both", expand=True, padx=20, pady=(20, 10))
        
        ctk.CTkFrame(paper, fg_color="#1f6aa5", corner_radius=10, height=60).pack(fill="x")
        ctk.CTkLabel(paper, text="E-TICKET COMMUTER LINE", font=("Segoe UI", 16, "bold"), text_color="white", bg_color="#1f6aa5").place(relx=0.5, rely=0.08, anchor="center")
        
        inf = ctk.CTkFrame(paper, fg_color="transparent")
        inf.pack(fill="both", expand=True, padx=20, pady=10)
        
        ctk.CTkLabel(inf, text=dt, font=("Segoe UI", 12), text_color="#555").pack(pady=(5, 0))
        
        rt = ctk.CTkFrame(inf, fg_color="transparent")
        rt.pack(pady=15)
        ctk.CTkLabel(rt, text=orig, font=("Segoe UI", 18, "bold"), text_color="#222").pack(side="left")
        ctk.CTkLabel(rt, text="  ➝  ", font=("Segoe UI", 18), text_color="#1f6aa5").pack(side="left")
        ctk.CTkLabel(rt, text=dest, font=("Segoe UI", 18, "bold"), text_color="#222").pack(side="left")
        
        ctk.CTkLabel(inf, text=f"Penumpang: {count} Orang", font=("Segoe UI", 14), text_color="#333").pack(pady=2)
        ctk.CTkLabel(inf, text=f"Total: Rp {total:,}".replace(",", "."), font=("Segoe UI", 26, "bold"), text_color="#d68a27").pack(pady=10)
        
        qr = ctk.CTkFrame(inf, width=120, height=120, fg_color="#222", corner_radius=5)
        qr.pack(pady=10)
        ctk.CTkLabel(qr, text="[ QR CODE ]\nScan di Gate", font=("Courier", 10), text_color="white").place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(inf, text=f"Kode Booking: {code}", font=("Courier", 14, "bold"), text_color="#333").pack(pady=5)

        ctk.CTkButton(res_win, text="Selesai", height=45, fg_color="#1f6aa5", corner_radius=22, font=("Segoe UI", 14, "bold"), command=self.init_home).pack(pady=(0, 25))

        self.navigate(res_win)

    def init_schedule(self):
        frm = ctk.CTkFrame(self.main_canvas, width=900, height=600, corner_radius=25, border_width=1, border_color="#555", fg_color="#1a1a1a", bg_color=CORNER_BLEND)
        frm.pack_propagate(False) 
        
        hdr = ctk.CTkFrame(frm, fg_color="transparent")
        hdr.pack(fill="x", padx=30, pady=(25, 10))
        ctk.CTkLabel(hdr, text="Jadwal Kereta Lokal", font=("Segoe UI", 26, "bold"), text_color="white").pack(side="left")
        ctk.CTkButton(hdr, text="✕", width=40, height=40, corner_radius=20, fg_color="#333", hover_color="#c42b1c", command=self.init_home).pack(side="right")
        
        scroll = ctk.CTkScrollableFrame(frm, fg_color="transparent", corner_radius=0)
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        
        data = [
            ("CL Dhoho", "Surabaya Kota ⇄ Blitar (Via Kertosono)", "Lintas Mataraman. Berhenti di Jombang, Kediri, Tulungagung.", "#1f6aa5"),
            ("CL Penataran", "Surabaya Kota ⇄ Blitar (Via Malang)", "Jalur pegunungan indah via Bangil & Malang.", "#2d8a68"),
            ("CL Jenggala", "Mojokerto ⇄ Sidoarjo", "Koneksi cepat Mojokerto - Sidoarjo - Tulangan.", "#d68a27"),
            ("CL Arjonegoro", "Sidoarjo ⇄ Bojonegoro", "Menghubungkan Sidoarjo, Surabaya hingga Bojonegoro.", "#8c27d6"),
            ("CL Supas", "Surabaya Kota ⇄ Pasuruan", "Komuter andalan warga Pasuruan dan Bangil.", "#c92a2a"),
            ("CL Blorasura", "Surabaya Pasarturi ⇄ Cepu", "Lintas Pantura Timur hingga perbatasan Jawa Tengah.", "#2a9dc9"),
            ("CL Sindro", "Sidoarjo ⇄ Indro (Gresik)", "Kereta penumpang masuk ke wilayah Gresik kota.", "#5c5c5c"),
        ]
        delay = 0
        for n, r, d, c in data:
            self.after(delay, lambda n=n, r=r, d=d, c=c: self.add_train_card(scroll, n, r, d, c))
            delay += 100 
        self.navigate(frm)

    def add_train_card(self, p, n, r, d, c):
        try:
            TrainCard(p, n, r, d, c).pack(fill="x", pady=5)
        except: pass

    def init_about(self):
        frm = ctk.CTkFrame(self.main_canvas, width=500, fg_color="#1a1a1a", corner_radius=25, border_width=1, border_color="#555", bg_color=CORNER_BLEND)
        
        ctk.CTkLabel(frm, text="Tentang Aplikasi", font=("Segoe UI", 22, "bold")).pack(pady=(30, 10))
        desc = "Aplikasi Pemesanan & Informasi\nKereta Api Lokal Jawa Timur.\n\nVersi 15.0 - Final Clean"
        ctk.CTkLabel(frm, text=desc, font=("Segoe UI", 14), text_color="#aaaaaa").pack(pady=10, padx=30)
        ctk.CTkButton(frm, text="Tutup", width=150, height=40, corner_radius=20, border_width=1, command=self.init_home).pack(pady=(20, 30))
        self.navigate(frm)

if __name__ == "__main__":
    app = CommuterJatimApp()
    app.mainloop()