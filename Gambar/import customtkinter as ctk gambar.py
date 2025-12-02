import customtkinter as ctk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk  # Tambahan library untuk gambar
import os

ctk.set_appearance_mode("system")  
ctk.set_default_color_theme("blue")

class KCI_East_Java_App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("KCI East Java")
        self.geometry("900x600")
        self.resizable(False, False)

        self.current_frame = None
        self.show_home()

    def switch_frame(self, new_frame):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = new_frame
        self.current_frame.pack(fill="both", expand=True)

    # --- FUNGSI BARU: Untuk memasang background di setiap frame ---
    def setup_background(self, frame):
        try:
            # Pastikan nama file sesuai dengan gambar yang Anda miliki (jpg/png)
            image_path = "C:\Users\HP\Downloads\KCI East Java Percobaan\Gambar\Menelusuri-Jejak-Sejarah-Kereta-Api-Indonesia-Bersama-PT-KAI.jpg" 
            
            # Cek apakah gambar ada untuk menghindari error
            if os.path.exists(image_path):
                bg_image = ctk.CTkImage(Image.open(image_path), size=(900, 600))
                bg_label = ctk.CTkLabel(frame, image=bg_image, text="")
                bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            else:
                print(f"File {image_path} tidak ditemukan. Menampilkan background polos.")
        except Exception as e:
            print(f"Error memuat gambar: {e}")
    # ---------------------------------------------------------------

    def show_home(self):
        frame = ctk.CTkFrame(self)
        self.setup_background(frame) # Panggil fungsi background di sini

        # fg_color="transparent" agar kotak label tidak menutupi gambar
        # text_color="white" agar tulisan terbaca (sesuaikan dengan warna gambar Anda)
        title = ctk.CTkLabel(frame, text="KCI East Java", font=("Poppins", 28, "bold"), 
                             fg_color="transparent", text_color="white")
        title.pack(pady=(100, 10)) # pady atas diperbesar sedikit agar agak ke tengah

        subtitle = ctk.CTkLabel(frame, text="Connecting East Java, One Line at a Time", font=("Poppins", 16),
                                fg_color="transparent", text_color="white")
        subtitle.pack(pady=10)

        ctk.CTkButton(frame, text="Lihat Jadwal", width=200, command=self.show_booking).pack(pady=10)
        ctk.CTkButton(frame, text="Daftar Kereta Api Lokal", width=200, command=self.show_schedule).pack(pady=10)
        ctk.CTkButton(frame, text="Tentang Aplikasi", width=200, command=self.show_about).pack(pady=10)
        ctk.CTkButton(frame, text="Keluar", width=200, fg_color="red", command=self.destroy).pack(pady=20)

        self.switch_frame(frame)

    def show_booking(self):
        frame = ctk.CTkFrame(self)
        self.setup_background(frame) # Panggil fungsi background di sini

        title = ctk.CTkLabel(frame, text="Jadwal Kereta Api Lokal Di Jawa Timur", font=("Poppins", 22, "bold"),
                             fg_color="transparent", text_color="white")
        title.pack(pady=20)

        nama_kereta_api = ctk.CTkComboBox(frame, values=["Commuter Line Penataran", "Commuter Line Dhoho", "Commuter Line Jenggala", "Commuter Line Arjonegoro", "Commuter Line BloraSura", "Commuter Line SuPas" ])
        
        station_values = ["Surabaya Kota", "Surabaya Gubeng", "Wonokromo", "Sepanjang", "Boharan", "Krian", "Kedinding", "Tarik", "Mojokerto", "Curahmalang", "Sumobito", "Peterongan", 
                          "Jombang", "Sembung", "Kertosono", "Purwoasri", "Papar", "Kediri", "Ngadiluwih", "Kras", "Ngujang", "Tulungagung", "Sumbergempol", "Ngunut", "Rejotangan", "Blitar", 
                          "Garum", "Talun", "Wlingi", "Kesamben", "Pogajih", "Sumberpucung", "Ngebruk", "Kepanjen", "Pakisaji", "Malang Kotalama", "Malang", "Blimbing", "Singosari", "Lawang", 
                          "Bangil", "Porong", "Tanggulangin", "Sidoarjo", "Gedangan", "Waru", "Surabaya Pasarturi", "Tandes", "Kandangan", "Indro", 
                          "Benowo", "Cerme", "Duduk", "Lamongan", "Pucuk","Babat", "Pasuruan", "Bowerno", "Sumberejo", "Kapas", "Bojonegoro", "Cepu"]
        
        asal = ctk.CTkComboBox(frame, values=station_values)
        tujuan = ctk.CTkComboBox(frame, values=station_values)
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
        frame = ctk.CTkFrame(self)
        self.setup_background(frame) # Panggil fungsi background di sini

        title = ctk.CTkLabel(frame, text="Jadwal KCI East Java", font=("Poppins", 22, "bold"),
                             fg_color="transparent", text_color="white")
        title.pack(pady=15)

        columns = ("Nama Kereta Api", "Kelas", "Relasi")
        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)
        
        # Mengatur style tabel sedikit agar font lebih jelas
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Poppins", 10, "bold"))
        style.configure("Treeview", font=("Poppins", 9))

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
        frame = ctk.CTkFrame(self)
        self.setup_background(frame) # Panggil fungsi background di sini

        title = ctk.CTkLabel(frame, text="Tentang Aplikasi KCI East Java", font=("Poppins", 22, "bold"),
                             fg_color="transparent", text_color="white")
        title.pack(pady=20)

        info_text = """Aplikasi ini dirancang untuk membantu pengguna
dalam melihat jadwal dan mengetahui informasi rute
kereta lokal di wilayah Jawa Timur.

Dibuat menggunakan Python & CustomTkinter."""
        
        label = ctk.CTkLabel(frame, text=info_text, font=("Poppins", 14), justify="center",
                             fg_color="transparent", text_color="white")
        label.pack(pady=10)

        ctk.CTkButton(frame, text="Kembali", command=self.show_home).pack(pady=15)

        self.switch_frame(frame)

if __name__ == "__main__":
    app = KCI_East_Java_App()
    app.mainloop()