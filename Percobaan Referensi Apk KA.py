import os
import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox, ttk

# Pillow is optional; we'll try to import it and otherwise warn the user
try:
    from PIL import Image, ImageTk
    _PIL_AVAILABLE = True
except Exception:
    _PIL_AVAILABLE = False

ctk.set_appearance_mode("system")  
ctk.set_default_color_theme("blue")

class KCI_East_Java_App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("KCI East Java")
        self.geometry("900x600")
        self.resizable(False, False)

        self.current_frame = None
        self.bg_image_tk = None
        self.bg_label = None
        self.bg_canvas = None

        # Try to load background image from the `Gambar` folder
        self._load_background_image()

        self.show_home()

    def _find_image_in_gambar(self):
        """Return first image path found in Gambar/ or None."""
        base_dir = os.path.dirname(__file__)
        gambar_dir = os.path.join(base_dir, "Gambar")
        if not os.path.isdir(gambar_dir):
            return None
        exts = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp')
        for fn in os.listdir(gambar_dir):
            if fn.lower().endswith(exts):
                return os.path.join(gambar_dir, fn)
        return None

    def _load_background_image(self):
        """Load and prepare the background image (resize to window)."""
        img_path = self._find_image_in_gambar()
        if not img_path:
            return
        if not _PIL_AVAILABLE:
            messagebox.showwarning("Pillow tidak ditemukan", "Pillow (PIL) tidak terinstall. Silakan install paket 'Pillow' untuk menggunakan background image (pip install Pillow).")
            return
        try:
            img = Image.open(img_path)
            # Resize to window geometry (900x600)
            img = img.resize((900, 600), Image.LANCZOS)
            self.bg_image_tk = ImageTk.PhotoImage(img)
            # Place the image on a tk.Canvas (more reliable layering)
            try:
                self.bg_canvas = tk.Canvas(self, width=900, height=600, highlightthickness=0)
                self.bg_canvas.create_image(0, 0, anchor="nw", image=self.bg_image_tk)
                self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
                try:
                    self.bg_canvas.lower()
                except Exception:
                    pass
            except Exception:
                # Fallback: use a label if canvas fails
                self.bg_label = tk.Label(self, image=self.bg_image_tk, bd=0)
                self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
                try:
                    self.bg_label.lower()
                except Exception:
                    pass
        except Exception as e:
            messagebox.showwarning("Gagal memuat gambar", f"Tidak dapat memuat gambar background:\n{e}")

    def switch_frame(self, new_frame):
        if self.current_frame is not None:
            try:
                self.current_frame.destroy()
            except Exception:
                pass
        self.current_frame = new_frame
        # Use place so the background label stays behind (if present)
        self.current_frame.place(x=0, y=0, relwidth=1, relheight=1)
        # Make sure the frame is above the background
        try:
            self.current_frame.lift()
        except Exception:
            pass

    def show_home(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")

        title = ctk.CTkLabel(frame, text="KCI East Java", font=("Poppins", 28, "bold"))
        title.pack(pady=10)

        subtitle = ctk.CTkLabel(frame, text="Connecting East Java, One Line at a Time", font=("Poppins", 16))
        subtitle.pack(pady=10)

        ctk.CTkButton(frame, text="Lihat Jadwal", width=200, command=self.show_booking).pack(pady=10)
        ctk.CTkButton(frame, text="Daftar Kereta Api Lokal", width=200, command=self.show_schedule).pack(pady=10)
        ctk.CTkButton(frame, text="Tentang Aplikasi", width=200, command=self.show_about).pack(pady=10)
        ctk.CTkButton(frame, text="Keluar", width=200, fg_color="red", command=self.destroy).pack(pady=20)

        self.switch_frame(frame)

    def show_booking(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")

        title = ctk.CTkLabel(frame, text="Jadwal Kereta Api Lokal Di Jawa Timur", font=("Poppins", 22, "bold"))
        title.pack(pady=20)

        nama_kereta_api = ctk.CTkComboBox(frame, values=["Commuter Line Penataran", "Commuter Line Dhoho", "Commuter Line Jenggala", "Commuter Line Arjonegoro", "Commuter Line BloraSura", "Commuter Line SuPas" ])
        asal = ctk.CTkComboBox(frame, values=["Surabaya Kota", "Surabaya Gubeng", "Wonokromo", "Sepanjang", "Boharan", "Krian", "Kedinding", "Tarik", "Mojokerto", "Curahmalang", "Sumobito", "Peterongan", 
                                              "Jombang", "Sembung", "Kertosono", "Purwoasri", "Papar", "Kediri", "Ngadiluwih", "Kras", "Ngujang", "Tulungagung", "Sumbergempol", "Ngunut", "Rejotangan", "Blitar", 
                                              "Garum", "Talun", "Wlingi", "Kesamben", "Pogajih", "Sumberpucung", "Ngebruk", "Kepanjen", "Pakisaji", "Malang Kotalama", "Malang", "Blimbing", "Singosari", "Lawang", 
                                              "Bangil", "Porong", "Tanggulangin", "Sidoarjo", "Gedangan", "Waru", "Wonokromo", "Surabaya Gubeng", "Surabaya Kota", "Surabaya Pasarturi", "Tandes", "Kandangan", "Indro", 
                                              "Benowo", "Cerme", "Duduk", "Lamongan", "Pucuk","Babat", "Pasuruan", "Bowerno", "Sumberejo", "Kapas", "Bojonegoro", "Cepu"])
        tujuan = ctk.CTkComboBox(frame, values=["Surabaya Kota", "Surabaya Gubeng", "Wonokromo", "Sepanjang", "Boharan", "Krian", "Kedinding", "Tarik", "Mojokerto", "Curahmalang", "Sumobito", "Peterongan", 
                                              "Jombang", "Sembung", "Kertosono", "Purwoasri", "Papar", "Kediri", "Ngadiluwih", "Kras", "Ngujang", "Tulungagung", "Sumbergempol", "Ngunut", "Rejotangan", "Blitar", 
                                              "Garum", "Talun", "Wlingi", "Kesamben", "Pogajih", "Sumberpucung", "Ngebruk", "Kepanjen", "Pakisaji", "Malang Kotalama", "Malang", "Blimbing", "Singosari", "Lawang", 
                                              "Bangil", "Porong", "Tanggulangin", "Sidoarjo", "Gedangan", "Waru", "Wonokromo", "Surabaya Gubeng", "Surabaya Kota", "Surabaya Pasarturi", "Tandes", "Kandangan", "Indro", 
                                              "Benowo", "Cerme", "Duduk", "Lamongan", "Pucuk","Babat", "Pasuruan", "Bowerno", "Sumberejo", "Kapas", "Bojonegoro", "Cepu"])
        tanggal = ctk.CTkEntry(frame, placeholder_text="Masukkan Tanggal")
        kelas = ctk.CTkComboBox(frame, values=["Ekonomi"])

        asal.pack(pady=5)
        tujuan.pack(pady=5)
        tanggal.pack(pady=5)
        kelas.pack(pady=5)

        def pesan_tiket():
            if asal.get() == tujuan.get():
               messagebox.showwarning("Kesalahan", "Stasiun asal dan tujuan tidak boleh sama!")
               return
            messagebox.showinfo("Berhasil", f"Jadwal Tersedia!\n\nRute: {asal.get()} → {tujuan.get()}\nKelas: {kelas.get()}")
             
        ctk.CTkButton(frame, text="Lihat Jadwal", command=pesan_tiket).pack(pady=15)
        ctk.CTkButton(frame, text="Kembali", command=self.show_home).pack(pady=10)

        self.switch_frame(frame)

    def show_schedule(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")

        title = ctk.CTkLabel(frame, text="Jadwal KCI East Java", font=("Poppins", 22, "bold"))
        title.pack(pady=15)

        columns = ("Nama Kereta Api", "Kelas", "Relasi")
        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)
        for col in columns:
            table.heading(col, text=col)
            table.column(col, width=400, anchor="center")

        jadwal = [
            ("Commuter Line Dhoho", "Ekonomi", "Surabaya Kota - Kertosono - Blitar - Malang - Surabaya Kota"),
            ("Commuter Line Penataran", "Ekonomi", "Surabaya Kota - Malang - Blitar - Kertosono - Surabaya Kota"),
            ("Commuter Line Jenggala", "Ekonomi", "Mojokerto - Tulangan - Indro"),
            ("Commuter Line Jenggala", "Ekonomi", "Indro - Tulangan - Mojokerto"),
            ("Commuter Line Arjonegoro", "Ekonomi", "Sidoarjo - Bojonegoro"),
            ("Commuter Line Arjonegoro", "Ekonomi", "Bojonegoro - Sidoarjo"),
            ("Commuter Line SuPas", "Ekonomi", "Surabaya Kota - Pasuruan"),
            ("Commuter Line SuPas", "Ekonomi", "Pasuruan - Surabaya Kota"),
            ("Commuter Line BloraSura", "Ekonomi", "Surabaya Pasarturi - Cepu"),
            ("Commuter Line BloraSura", "Ekonomi", "Cepu - Surabaya Pasarturi"),
        ]

        for row in jadwal:
            table.insert("", "end", values=row)

        table.pack(pady=10)
        ctk.CTkButton(frame, text="Kembali", command=self.show_home).pack(pady=10)

        self.switch_frame(frame)

    def show_about(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")

        title = ctk.CTkLabel(frame, text="Tentang Aplikasi KCI East Java", font=("Poppins", 22, "bold"))
        title.pack(pady=20)

        info_text = """Aplikasi ini dirancang untuk membantu pengguna
dalam melihat jadwal dan mengetahui informasi rute
kereta lokal di wilayah Jawa Timur.

Dibuat menggunakan Python & CustomTkinter."""
        label = ctk.CTkLabel(frame, text=info_text, font=("Poppins", 14), justify="center")
        label.pack(pady=10)

        ctk.CTkButton(frame, text="Kembali", command=self.show_home).pack(pady=15)

        self.switch_frame(frame)

if __name__ == "__main__":
    app = KCI_East_Java_App()
    app.mainloop()