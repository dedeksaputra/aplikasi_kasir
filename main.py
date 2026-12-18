#PENJELSAN singkat mengenai aplikasi kasir sederhana ini.
#1 APLIKASI KASIR SEDERHANA MENGGUNAKAN LIBRARY CUSTOMTKINTER SEBAGAI OUTPUT GUI
#2 APLIKASI INI DI DASARI DARI PEMBELAJARAN PERTEMUAN 1-8 PENGENALAN PEMOGRAMAN 1
#3 APLIKASI INI ADA TAMBAHAAN CODE YG BELUM KITA PELAJARI HANYA SAJA UNTUK MENINGKATKAN SEMANGAT KITA TERHADAP PEMOGRAMAN DAN MEMBUAT KITA SEMAKIN TERTARIK UNTUK BELAJAR PEMOGRAMAN, JADI OUTPUT YG AWAL HANYA BERUPA PRINT DI TERMINAL KITA UBAH MENJADI OUTPUT GUI DENGAN LIBRARY CUSTOMTKINTER AGAR LEBIH MENARIK DAN MEMBUAT KITA SEMAKIN TERTARIK UNTUK BELAJAR PEMOGRAMAN.
#=============================================================================================================
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class AplikasiKasir(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Aplikasi Kasir")
        self.geometry("1100x650")
        self.minsize(900, 550)

        # Penyimpanan data sementara KITA MENGGUNAKAN ARRAY / LIST UNTUK MENYIMPAN DATA BARANG DAN DATA PENJUALAN sesuai dengan materi pembelajaran sebelumnya,
        # UNTUK PENGEMBANGAN LEBIH LANJUT BISA MENGGUNAKAN SQLLITE DAN SQL LAINYA...
        
        # ARRAY / LIST DALAM KASUS PEMBELAJARAN SEBELUMNYA KITA TELAH PELAJARI LIST_DATA = ['APEL', 'PISANG', 'SUSU']
        self.data_barang = [
            {
                    "id": 1,
                    "nama": "Indomie",
                    "kategori": "Makanan",
                    "harga": 3000,
                    "stok": 100,
                    "expired": "2023-12-31"
                },
            {
                    "id": 2,
                    "nama": "Teh Botol",
                    "kategori": "Minuman",
                    "harga": 5000,
                    "stok": 50,
                    "expired": "2024-01-15"
                },
            {
                    "id": 3,
                    "nama": "Susu Ultra",
                    "kategori": "Minuman",
                    "harga": 10000,
                    "stok": 30,
                    "expired": "2024-02-28"
                },
            {
                    "id": 4,
                    "nama": "Roti Tawar",
                    "kategori": "Makanan",
                    "harga": 15000,
                    "stok": 20,
                    "expired": "2023-11-30"
                },
        ]
        self.keranjang = []
        self.data_penjualan = []

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # SIDEBAR
        self.sidebar = ctk.CTkFrame(
            self, width=220, corner_radius=0
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="APLIKASI KASIR",
            font=("Arial", 20, "bold")
        ).pack(pady=30)

        menu = [
            "Dashboard",
            "Data Barang",
            "Penjualan",
            "Laporan Penjualan",
            "Cek Expired"
        ]
        
#PERTEMUAN 2 (PERULANGAN) UNTUK MENAMPILKAN DATA DARI LIST_DATA = ['APEL', 'PISANG', 'SUSU'] KITA MENGGUNAKAN LOOPING FOR
        for nama in menu:
            ctk.CTkButton(
                self.sidebar,
                text=nama,
                height=40,
                anchor="w",
                command=lambda halaman=nama: self.show_page(halaman)
            ).pack(fill="x", padx=15, pady=6)

        # AREA KONTEN
        self.content = ctk.CTkFrame(
            self, corner_radius=0, fg_color="transparent"
        )
        self.content.grid(
            row=0, column=1, sticky="nsew",
            padx=25, pady=25
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(2, weight=1)

        self.show_page("Dashboard")

    # =========================
    # NAVIGASI
    # =========================

    def show_page(self, halaman):

        for widget in self.content.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.content,
            text=halaman,
            font=("Arial", 28, "bold"),
            anchor="w"
        ).grid(
            row=0, column=0, sticky="ew",
            pady=(10, 25)
        )

#PERTEMUAN 3 KONDISI / PERCABANGAN
        if halaman == "Dashboard":
            self.halaman_dashboard()

        elif halaman == "Data Barang":
            self.halaman_data_barang()

        elif halaman == "Penjualan":
            self.halaman_penjualan()

        elif halaman == "Laporan Penjualan":
            self.halaman_laporan()

        elif halaman == "Cek Expired":
            self.halaman_expired()
            
    #  interface
    # ====================================================
    
    # =========================
    # DASHBOARD
    # =========================

  
    def halaman_dashboard(self):

        # Menghitung total penjualan
        total_penjualan = sum(
            transaksi["total"]
            for transaksi in self.data_penjualan
        )

        # Menghitung jumlah barang yang sudah expired
        total_expired = sum(
            1 for barang in self.data_barang
            if self.cek_status_expired(barang["expired"]) == "Sudah Expired"
        )

        # Menghitung total barang
        total_barang = len(self.data_barang)

        # Menghitung total transaksi
        total_transaksi = len(self.data_penjualan)

        # Format rupiah
        format_rupiah = f"Rp {total_penjualan:,.0f}".replace(",", ".")

        # =========================
        # KARTU STATISTIK
        # =========================

        statistik = ctk.CTkFrame(self.content, fg_color="transparent")
        statistik.grid(row=1, column=0, sticky="ew", padx=10, pady=10)

        for i in range(3):
            statistik.grid_columnconfigure(i, weight=1)

        data = [
            ("Total Barang", str(total_barang), "📦"),
            ("Total Penjualan", format_rupiah, "💰"),
            ("Barang Expired", str(total_expired), "⚠️")
        ]

        for i, (judul, nilai, ikon) in enumerate(data):

            kartu = ctk.CTkFrame(
                statistik,
                height=120,
                corner_radius=12
            )
            kartu.grid(
                row=0,
                column=i,
                sticky="ew",
                padx=8
            )
            kartu.grid_propagate(False)

            ctk.CTkLabel(
                kartu,
                text=f"{ikon}  {judul}",
                font=("Arial", 14)
            ).pack(anchor="w", padx=15, pady=(18, 5))

            ctk.CTkLabel(
                kartu,
                text=nilai,
                font=("Arial", 24, "bold")
            ).pack(anchor="w", padx=15)

        # =========================
        # RINGKASAN TRANSAKSI
        # =========================

        frame_transaksi = ctk.CTkFrame(
            self.content,
            corner_radius=12
        )
        frame_transaksi.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=18,
            pady=10
        )

        ctk.CTkLabel(
            frame_transaksi,
            text="Ringkasan Penjualan",
            font=("Arial", 18, "bold")
        ).pack(anchor="w", padx=15, pady=(15, 5))

        ctk.CTkLabel(
            frame_transaksi,
            text=f"Total Transaksi: {total_transaksi}",
            font=("Arial", 13)
        ).pack(anchor="w", padx=15, pady=(0, 10))

#percabangan
        if not self.data_penjualan:

            ctk.CTkLabel(
                frame_transaksi,
                text="Belum ada transaksi penjualan.",
                text_color="gray"
            ).pack(pady=30)

        else:

            for transaksi in reversed(self.data_penjualan[-5:]):

                baris = ctk.CTkFrame(
                    frame_transaksi,
                    fg_color="transparent"
                )
                baris.pack(fill="x", padx=15, pady=5)

                kiri = ctk.CTkFrame(
                    baris,
                    fg_color="transparent"
                )
                kiri.pack(side="left", fill="x", expand=True)

                ctk.CTkLabel(
                    kiri,
                    text=f"Transaksi #{transaksi['id']}",
                    font=("Arial", 13, "bold")
                ).pack(anchor="w")

                ctk.CTkLabel(
                    kiri,
                    text=transaksi["tanggal"],
                    font=("Arial", 11),
                    text_color="gray"
                ).pack(anchor="w")

                ctk.CTkLabel(
                    baris,
                    text=f"Rp {transaksi['total']:,.0f}".replace(",", "."),
                    font=("Arial", 13, "bold")
                ).pack(side="right", padx=10)

    # =========================
    # HALAMAN DATA BARANG
    # =========================

    def halaman_data_barang(self):

        # Toolbar
        toolbar = ctk.CTkFrame(
            self.content, fg_color="transparent"
        )
        toolbar.grid(
            row=1, column=0,
            sticky="ew", pady=(0, 15)
        )

        toolbar.grid_columnconfigure(0, weight=1)

        self.search_entry = ctk.CTkEntry(
            toolbar,
            placeholder_text="Cari nama barang...",
            height=38
        )
        self.search_entry.grid(
            row=0, column=0,
            sticky="ew", padx=(0, 10)
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.tampilkan_barang()
        )

        ctk.CTkButton(
            toolbar,
            text="+ Tambah Barang",
            height=38,
            command=self.form_barang
        ).grid(row=0, column=1)

        # Area tabel
        self.tabel = ctk.CTkScrollableFrame(
            self.content,
            corner_radius=10
        )
        self.tabel.grid(
            row=2, column=0,
            sticky="nsew"
        )

        self.tampilkan_barang()
        

    def halaman_expired(self):

        # Filter barang yang mendekati atau sudah expired
        daftar = []

        for barang in self.data_barang:

            status = self.cek_status_expired(
                barang["expired"]
            )

            if status != "Aman":
                daftar.append((barang, status))

        # Ringkasan
        expired = sum(
            1 for barang, status in daftar
            if status == "Sudah Expired"
        )

        mendekati = sum(
            1 for barang, status in daftar
            if status == "Mendekati Expired"
        )

        ringkasan = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        ringkasan.grid(row=1, column=0, sticky="ew", pady=10)

        ringkasan.grid_columnconfigure((0, 1), weight=1)

        for i, (judul, nilai, warna) in enumerate([
            ("Sudah Expired", expired, "#DC3545"),
            ("Mendekati Expired", mendekati, "#E69B00")
        ]):

            kartu = ctk.CTkFrame(
                ringkasan,
                height=90,
                fg_color=warna,
                corner_radius=10
            )
            kartu.grid(
                row=0, column=i,
                sticky="ew", padx=5
            )
            kartu.grid_propagate(False)

            ctk.CTkLabel(
                kartu,
                text=judul,
                text_color="white",
                font=("Arial", 14)
            ).pack(pady=(15, 3))

            ctk.CTkLabel(
                kartu,
                text=str(nilai),
                text_color="white",
                font=("Arial", 25, "bold")
            ).pack()

        # Tabel
        tabel = ctk.CTkScrollableFrame(self.content)
        tabel.grid(
            row=2, column=0,
            sticky="nsew", pady=15
        )

        tabel.grid_columnconfigure(0, weight=2)
        tabel.grid_columnconfigure(1, weight=1)
        tabel.grid_columnconfigure(2, weight=1)
        tabel.grid_columnconfigure(3, weight=2)

        header = ["Nama Barang", "Stok", "Expired", "Status"]

        for i, judul in enumerate(header):
            ctk.CTkLabel(
                tabel,
                text=judul,
                font=("Arial", 13, "bold")
            ).grid(
                row=0, column=i,
                padx=10, pady=12, sticky="w"
            )

        if not daftar:
            ctk.CTkLabel(
                tabel,
                text="Tidak ada barang yang mendekati expired.",
                font=("Arial", 14)
            ).grid(
                row=1, column=0,
                columnspan=4, pady=30
            )
            return

        # Isi tabel
        for i, (barang, status) in enumerate(daftar, start=1):

            warna = (
                "#DC3545"
                if status == "Sudah Expired"
                else "#E69B00"
            )

            nilai = [
                barang["nama"],
                str(barang["stok"]),
                barang["expired"],
                status
            ]

            for j, teks in enumerate(nilai):

                ctk.CTkLabel(
                    tabel,
                    text=teks,
                    font=("Arial", 12),
                    text_color=warna if j == 3 else None
                ).grid(
                    row=i, column=j,
                    padx=10, pady=12, sticky="w"
                )
                

    # =========================
    # HALAMAN PENJUALAN
    # =========================

    def halaman_penjualan(self):

        # PILIH BARANG
        frame_input = ctk.CTkFrame(self.content)
        frame_input.grid(
            row=1, column=0,
            sticky="ew", pady=10
        )

        frame_input.grid_columnconfigure(0, weight=2)

        ctk.CTkLabel(
            frame_input,
            text="Pilih Barang",
            font=("Arial", 13, "bold")
        ).grid(row=0, column=0, padx=15, pady=(12, 3), sticky="w")

        daftar_nama = [b["nama"] for b in self.data_barang]

        if daftar_nama:
            pilihan = daftar_nama
            state = "normal"
        else:
            pilihan = ["Belum ada barang"]
            state = "disabled"

        self.pilihan_barang = ctk.CTkOptionMenu(
            frame_input,
            values=pilihan,
            state=state
        )
        self.pilihan_barang.grid(
            row=1, column=0,
            padx=15, pady=(3, 12), sticky="ew"
        )

        ctk.CTkLabel(
            frame_input,
            text="Jumlah",
            font=("Arial", 13, "bold")
        ).grid(row=0, column=1, padx=10, pady=(12, 3))

        self.input_jumlah = ctk.CTkEntry(
            frame_input,
            width=80,
            height=35
        )
        self.input_jumlah.insert(0, "1")
        self.input_jumlah.grid(
            row=1, column=1,
            padx=10, pady=(3, 12)
        )

        ctk.CTkButton(
            frame_input,
            text="+ Add",
            height=35,
            command=self.tambah_keranjang
        ).grid(
            row=1, column=2,
            padx=15, pady=(3, 12)
        )

        # KERANJANG
        self.tabel_keranjang = ctk.CTkScrollableFrame(
            self.content,
            label_text="Keranjang Belanja"
        )
        self.tabel_keranjang.grid(
            row=2, column=0,
            sticky="nsew", pady=10
        )

        self.tabel_keranjang.grid_columnconfigure(0, weight=2)
        self.tabel_keranjang.grid_columnconfigure(1, weight=1)
        self.tabel_keranjang.grid_columnconfigure(2, weight=1)
        self.tabel_keranjang.grid_columnconfigure(3, weight=1)
        self.tabel_keranjang.grid_columnconfigure(4, weight=1)

        # PEMBAYARAN
        frame_bayar = ctk.CTkFrame(self.content)
        frame_bayar.grid(
            row=3, column=0,
            sticky="ew", pady=10
        )

        self.label_total = ctk.CTkLabel(
            frame_bayar,
            text="Total: Rp 0",
            font=("Arial", 20, "bold")
        )
        self.label_total.pack(anchor="w", padx=15, pady=8)

        ctk.CTkLabel(
            frame_bayar,
            text="Uang Pembayaran"
        ).pack(anchor="w", padx=15)

        self.input_bayar = ctk.CTkEntry(
            frame_bayar,
            placeholder_text="Masukkan nominal pembayaran",
            height=35
        )
        self.input_bayar.pack(
            fill="x", padx=15, pady=5
        )

        self.input_bayar.bind(
            "<KeyRelease>",
            lambda event: self.hitung_kembalian()
        )

        self.label_kembalian = ctk.CTkLabel(
            frame_bayar,
            text="Kembalian: Rp 0",
            font=("Arial", 16, "bold")
        )
        self.label_kembalian.pack(
            anchor="w", padx=15, pady=5
        )

        ctk.CTkButton(
            frame_bayar,
            text="PROSES PEMBAYARAN",
            height=40,
            fg_color="#198754",
            hover_color="#146c43",
            command=self.proses_pembayaran
        ).pack(
            fill="x", padx=15, pady=12
        )

        self.tampilkan_keranjang()


    # =========================
    # TAMBAH BARANG KE KERANJANG
    # =========================

    def tambah_keranjang(self):

        if not self.data_barang:
            messagebox.showwarning(
                "Peringatan",
                "Belum ada barang yang tersedia!"
            )
            return

        nama = self.pilihan_barang.get()

        barang = next(
            (b for b in self.data_barang if b["nama"] == nama),
            None
        )

        if barang is None:
            return

        try:
            jumlah = int(self.input_jumlah.get())

            if jumlah <= 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Jumlah harus berupa angka lebih dari 0!"
            )
            return

        # Cek barang yang sudah ada di keranjang
        item = next(
            (k for k in self.keranjang if k["id"] == barang["id"]),
            None
        )

        jumlah_lama = item["jumlah"] if item else 0

        if jumlah + jumlah_lama > barang["stok"]:
            messagebox.showwarning(
                "Stok Tidak Cukup",
                f"Stok tersedia hanya {barang['stok']}!"
            )
            return

        # Jika barang sudah ada, tambahkan jumlah
        if item:

            item["jumlah"] += jumlah
            item["subtotal"] = item["harga"] * item["jumlah"]

        else:

            #kita telah mempelajari append() untuk menambahkan data ke dalam list_data = ['APEL', 'PISANG', 'SUSU'] sesuai dengan materi pembelajaran sebelumnya, disini kita menggunakan append() untuk menambahkan data ke dalam keranjang belanja.
            self.keranjang.append({
                "id": barang["id"],
                "nama": barang["nama"],
                "harga": barang["harga"],
                "jumlah": jumlah,
                "subtotal": barang["harga"] * jumlah
            })

        self.tampilkan_keranjang()


    # =========================
    # TAMPILKAN KERANJANG
    # =========================

    def tampilkan_keranjang(self):

        for widget in self.tabel_keranjang.winfo_children():
            widget.destroy()

        header = ["Nama Barang", "Harga", "Jumlah", "Subtotal", "Aksi"]

        for i, judul in enumerate(header):

            ctk.CTkLabel(
                self.tabel_keranjang,
                text=judul,
                font=("Arial", 12, "bold")
            ).grid(
                row=0, column=i,
                padx=10, pady=10, sticky="w"
            )


#enumerate() adalah fungsi bawaan Python yang digunakan untuk mengembalikan indeks dan nilai dari sebuah iterable (seperti list, tuple, atau string) secara bersamaan. Fungsi ini sangat berguna ketika kita ingin mengakses elemen-elemen dalam iterable beserta posisinya (indeks) dalam satu loop. Sintaks dasar dari enumerate() adalah sebagai berikut:
#enumerate mengembalikan pasangan indeks dan nilai dari iterable yang diberikan. Indeks dimulai dari 0 secara default, tetapi kita dapat menentukan nilai awal indeks dengan menggunakan parameter start. Fungsi ini sangat berguna ketika kita ingin mengakses elemen-elemen dalam iterable beserta posisinya (indeks) dalam satu loop.
        for i, item in enumerate(self.keranjang, start=1):

            nilai = [
                item["nama"],
                f"Rp {item['harga']:,}",
                str(item["jumlah"]),
                f"Rp {item['subtotal']:,}"
            ]

            for j, teks in enumerate(nilai):

                ctk.CTkLabel(
                    self.tabel_keranjang,
                    text=teks
                ).grid(
                    row=i, column=j,
                    padx=10, pady=10, sticky="w"
                )
#lambda adalah fungsi anonim (anonymous function) dalam Python yang digunakan untuk membuat fungsi sederhana tanpa harus mendefinisikannya dengan kata kunci def. Fungsi lambda biasanya digunakan untuk operasi singkat atau sebagai argumen dalam fungsi lain. Sintaks dasar dari lambda adalah sebagai berikut:
#lambda argumen: ekspresi
            ctk.CTkButton(
                self.tabel_keranjang,
                text="Hapus",
                width=60,
                height=28,
                fg_color="#DC3545",
                hover_color="#B02A37",
                command=lambda b=item: self.hapus_keranjang(b)
            ).grid(
                row=i, column=4,
                padx=5, pady=5
            )

        total = sum(
            item["subtotal"] for item in self.keranjang
        )

        self.label_total.configure(
            text=f"Total: Rp {total:,}"
        )

        self.hitung_kembalian()


    # =========================
    # HAPUS ITEM KERANJANG
    # =========================

    def hapus_keranjang(self, item):

        self.keranjang.remove(item)
        self.tampilkan_keranjang()


    # =========================
    # HITUNG KEMBALIAN
    # =========================

    def hitung_kembalian(self):

        total = sum(
            item["subtotal"] for item in self.keranjang
        )

        try:
            bayar = int(self.input_bayar.get())

            kembalian = bayar - total

            if kembalian >= 0:
                teks = f"Kembalian: Rp {kembalian:,}"
            else:
                teks = f"Kurang: Rp {abs(kembalian):,}"

        except ValueError:
            teks = "Kembalian: Rp 0"

        self.label_kembalian.configure(text=teks)


    # =========================
    # PROSES PEMBAYARAN
    # =========================

    def proses_pembayaran(self):

        if not self.keranjang:
            messagebox.showwarning(
                "Peringatan",
                "Keranjang masih kosong!"
            )
            return

        try:
            bayar = int(self.input_bayar.get())

            if bayar < 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan nominal pembayaran yang valid!"
            )
            return

        total = sum(
            item["subtotal"] for item in self.keranjang
        )

        if bayar < total:
            messagebox.showwarning(
                "Pembayaran Kurang",
                "Nominal pembayaran belum mencukupi!"
            )
            return

        # Periksa ulang stok sebelum transaksi
        for item in self.keranjang:

            barang = next(
                (b for b in self.data_barang if b["id"] == item["id"]),
                None
            )

            if barang is None or barang["stok"] < item["jumlah"]:
                messagebox.showerror(
                    "Kesalahan",
                    f"Stok {item['nama']} tidak mencukupi!"
                )
                return

        kembalian = bayar - total

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Pembayaran",
            f"Total: Rp {total:,}\n"
            f"Bayar: Rp {bayar:,}\n"
            f"Kembalian: Rp {kembalian:,}\n\n"
            "Proses transaksi?"
        )

        if not konfirmasi:
            return

        # Kurangi stok
        for item in self.keranjang:

            barang = next(
                b for b in self.data_barang
                if b["id"] == item["id"]
            )

            barang["stok"] -= item["jumlah"]

        # Simpan transaksi
        id_transaksi = len(self.data_penjualan) + 1

        self.data_penjualan.append({
            "id": id_transaksi,
            "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "items": [item.copy() for item in self.keranjang],
            "total": total,
            "bayar": bayar,
            "kembalian": kembalian
        })

        # Kosongkan keranjang
        self.keranjang.clear()
        self.input_bayar.delete(0, "end")

        self.tampilkan_keranjang()

        messagebox.showinfo(
            "Transaksi Berhasil",
            f"Transaksi #{id_transaksi} berhasil!\n\n"
            f"Total: Rp {total:,}\n"
            f"Bayar: Rp {bayar:,}\n"
            f"Kembalian: Rp {kembalian:,}"
        )
        

    # =========================
    # HALAMAN LAPORAN PENJUALAN
    # =========================

    def halaman_laporan(self):

        # Hitung ringkasan
        jumlah_transaksi = len(self.data_penjualan)

        total_omzet = sum(
            transaksi["total"]
            for transaksi in self.data_penjualan
        )

        total_item = sum(
            sum(item["jumlah"] for item in transaksi["items"])
            for transaksi in self.data_penjualan
        )

        # RINGKASAN
        ringkasan = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        ringkasan.grid(
            row=1, column=0,
            sticky="ew", pady=(0, 15)
        )

        for i in range(3):
            ringkasan.grid_columnconfigure(i, weight=1)

        data_ringkasan = [
            ("Total Transaksi", str(jumlah_transaksi)),
            ("Total Item Terjual", str(total_item)),
            ("Total Omzet", f"Rp {total_omzet:,}")
        ]

        for i, (judul, nilai) in enumerate(data_ringkasan):

            kartu = ctk.CTkFrame(
                ringkasan,
                height=100,
                corner_radius=10
            )
            kartu.grid(
                row=0, column=i,
                sticky="ew", padx=5
            )
            kartu.grid_propagate(False)

            ctk.CTkLabel(
                kartu,
                text=judul,
                font=("Arial", 13)
            ).pack(pady=(18, 5))

            ctk.CTkLabel(
                kartu,
                text=nilai,
                font=("Arial", 20, "bold")
            ).pack()

        # TABEL TRANSAKSI
        tabel = ctk.CTkScrollableFrame(
            self.content,
            label_text="Riwayat Transaksi"
        )
        tabel.grid(
            row=2, column=0,
            sticky="nsew"
        )

        kolom = [
            ("ID", 0.5),
            ("Tanggal", 1.8),
            ("Jumlah Item", 1),
            ("Total", 1.5),
            ("Aksi", 1)
        ]

        for i, (judul, ukuran) in enumerate(kolom):

            tabel.grid_columnconfigure(i, weight=1)

            ctk.CTkLabel(
                tabel,
                text=judul,
                font=("Arial", 12, "bold")
            ).grid(
                row=0, column=i,
                padx=8, pady=12, sticky="w"
            )

        if not self.data_penjualan:

            ctk.CTkLabel(
                tabel,
                text="Belum ada transaksi penjualan.",
                font=("Arial", 14)
            ).grid(
                row=1, column=0,
                columnspan=5, pady=30
            )
            return

        # Tampilkan transaksi terbaru di atas
        for i, transaksi in enumerate(
            reversed(self.data_penjualan), start=1
        ):

            jumlah = sum(
                item["jumlah"]
                for item in transaksi["items"]
            )

            nilai = [
                transaksi["id"],
                transaksi["tanggal"],
                jumlah,
                f"Rp {transaksi['total']:,}"
            ]

            for j, teks in enumerate(nilai):

                ctk.CTkLabel(
                    tabel,
                    text=str(teks),
                    font=("Arial", 11)
                ).grid(
                    row=i, column=j,
                    padx=8, pady=12, sticky="w"
                )

            ctk.CTkButton(
                tabel,
                text="Detail",
                width=65,
                height=28,
                command=lambda t=transaksi: self.detail_transaksi(t)
            ).grid(
                row=i, column=4,
                padx=5, pady=5
            )


    # =========================
    # DETAIL TRANSAKSI
    # =========================

    def detail_transaksi(self, transaksi):

        popup = ctk.CTkToplevel(self)

        popup.title(
            f"Detail Transaksi #{transaksi['id']}"
        )

        popup.geometry("480x500")
        popup.resizable(False, False)

        popup.transient(self)
        popup.grab_set()

        ctk.CTkLabel(
            popup,
            text="DETAIL TRANSAKSI",
            font=("Arial", 22, "bold")
        ).pack(pady=(20, 10))

        informasi = (
            f"ID Transaksi : #{transaksi['id']}\n"
            f"Tanggal : {transaksi['tanggal']}"
        )

        ctk.CTkLabel(
            popup,
            text=informasi,
            justify="left",
            font=("Arial", 13)
        ).pack(anchor="w", padx=25, pady=10)

        # TABEL DETAIL
        tabel = ctk.CTkScrollableFrame(
            popup,
            label_text="Barang Dibeli"
        )
        tabel.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        tabel.grid_columnconfigure(0, weight=2)
        tabel.grid_columnconfigure(1, weight=1)
        tabel.grid_columnconfigure(2, weight=1)

        header = ["Barang", "Jumlah", "Subtotal"]

        for i, judul in enumerate(header):

            ctk.CTkLabel(
                tabel,
                text=judul,
                font=("Arial", 12, "bold")
            ).grid(
                row=0, column=i,
                padx=5, pady=10, sticky="w"
            )

        for i, item in enumerate(transaksi["items"], start=1):

            nilai = [
                item["nama"],
                item["jumlah"],
                f"Rp {item['subtotal']:,}"
            ]

            for j, teks in enumerate(nilai):

                ctk.CTkLabel(
                    tabel,
                    text=str(teks)
                ).grid(
                    row=i, column=j,
                    padx=5, pady=10, sticky="w"
                )

        # RINGKASAN PEMBAYARAN
        total = transaksi["total"]
        bayar = transaksi["bayar"]
        kembalian = transaksi["kembalian"]

        ringkasan = (
            f"Total Belanja : Rp {total:,}\n"
            f"Pembayaran : Rp {bayar:,}\n"
            f"Kembalian : Rp {kembalian:,}"
        )

        ctk.CTkLabel(
            popup,
            text=ringkasan,
            justify="left",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=25, pady=15)

        ctk.CTkButton(
            popup,
            text="Tutup",
            command=popup.destroy
        ).pack(fill="x", padx=25, pady=(0, 15))




    # =========================
    # TAMPILKAN DATA
    # =========================


    def tampilkan_barang(self):

        for widget in self.tabel.winfo_children():
            widget.destroy()

        # Header dan isi memakai grid yang sama agar batas setiap kolom sejajar.
        kolom = [
        ("ID", 45),
        ("Nama Barang", 190),
        ("Kategori", 115),
        ("Harga", 105),
        ("Stok", 60),
        ("Expired", 105),
        ("Aksi", 160)
        ]
        # Filter pencarian
        keyword = self.search_entry.get().lower()

        hasil = [
            barang for barang in self.data_barang
            if keyword in barang["nama"].lower()
        ]

        for i, (_, lebar) in enumerate(kolom):
            self.tabel.grid_columnconfigure(i, weight=lebar)

        # Header tabel
        for i, (teks, _) in enumerate(kolom):
            ctk.CTkLabel(
                self.tabel,
                text=teks,
                font=("Arial", 12, "bold"),
                anchor="w",
                text_color="#1F2937",
                # fg_color="#E8EEF7"
            ).grid(
                row=0,
                column=i,
                padx=5,
                pady=(5, 8),
                sticky="ew"
            )

        if not hasil:
            ctk.CTkLabel(
                self.tabel,
                text="Belum ada data barang.",
                font=("Arial", 14)
            ).grid(row=1, column=0, columnspan=len(kolom), pady=30)
            return

        # Baris data
        for nomor_baris, barang in enumerate(hasil, start=1):
            nilai = [
                barang["id"],
                barang["nama"],
                barang["kategori"],
                f"Rp {barang['harga']:,}",
                barang["stok"],
                barang["expired"]
            ]

            for i, teks in enumerate(nilai):
                ctk.CTkLabel(
                    self.tabel,
                    text=str(teks),
                    font=("Arial", 11),
                    anchor="w",
                    # fg_color="#F5F7FA"
                ).grid(
                    row=nomor_baris,
                    column=i,
                    padx=5,
                    pady=12,
                    sticky="ew"
                )

            aksi = ctk.CTkFrame(
                self.tabel,
                # fg_color="#F5F7FA"
            )
            aksi.grid(
                row=nomor_baris,
                column=6,
                padx=5,
                pady=3,
                sticky="ew"
            )

            ctk.CTkButton(
                aksi,
                text="Edit",
                width=50,
                height=28,
                command=lambda b=barang: self.form_barang(b)
            ).pack(side="left", padx=2)

            ctk.CTkButton(
                aksi,
                text="Hapus",
                width=55,
                height=28,
                fg_color="#DC3545",
                hover_color="#B02A37",
                command=lambda b=barang: self.hapus_barang(b)
            ).pack(side="left", padx=2)

    # =========================
    # FORM TAMBAH / EDIT
    # =========================

    def form_barang(self, barang=None):

        edit_mode = barang is not None

        popup = ctk.CTkToplevel(self)
        popup.title(
            "Edit Barang" if edit_mode else "Tambah Barang"
        )
        popup.geometry("400x510")
        popup.resizable(False, False)

        popup.transient(self)
        popup.grab_set()

        ctk.CTkLabel(
            popup,
            text="Edit Barang" if edit_mode else "Tambah Barang",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        fields = [
            ("Nama Barang", "nama"),
            ("Kategori", "kategori"),
            ("Harga", "harga"),
            ("Stok", "stok"),
            ("Tanggal Expired (YYYY-MM-DD)", "expired")
        ]

        entries = {}

        for label, key in fields:

            ctk.CTkLabel(
                popup,
                text=label,
                anchor="w"
            ).pack(fill="x", padx=35)

            entry = ctk.CTkEntry(
                popup,
                height=35,
                placeholder_text=label
            )
            entry.pack(fill="x", padx=35, pady=(3, 10))

            if edit_mode:
                entry.insert(0, str(barang[key]))

            entries[key] = entry

        def simpan():

            nama = entries["nama"].get().strip()
            kategori = entries["kategori"].get().strip()
            harga = entries["harga"].get().strip()
            stok = entries["stok"].get().strip()
            expired = entries["expired"].get().strip()

            # Validasi kosong
            if not all([nama, kategori, harga, stok, expired]):
                messagebox.showwarning(
                    "Peringatan",
                    "Semua field harus diisi!",
                    parent=popup
                )
                return

            # Validasi angka
            try:
                harga = int(harga)
                stok = int(stok)

                if harga <= 0 or stok < 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Kesalahan",
                    "Harga harus lebih dari 0 dan stok tidak boleh negatif.",
                    parent=popup
                )
                return

            # Validasi tanggal
            try:
                datetime.strptime(expired, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror(
                    "Kesalahan",
                    "Format tanggal harus YYYY-MM-DD.",
                    parent=popup
                )
                return

            # Update atau Create
            if edit_mode:

                barang["nama"] = nama
                barang["kategori"] = kategori
                barang["harga"] = harga
                barang["stok"] = stok
                barang["expired"] = expired

                pesan = "Data barang berhasil diperbarui!"

            else:

                id_baru = max(
                    [b["id"] for b in self.data_barang],
                    default=0
                ) + 1

                self.data_barang.append({
                    "id": id_baru,
                    "nama": nama,
                    "kategori": kategori,
                    "harga": harga,
                    "stok": stok,
                    "expired": expired
                })

                pesan = "Barang berhasil ditambahkan!"

            popup.destroy()

            self.tampilkan_barang()
            messagebox.showinfo("Berhasil", pesan)

        ctk.CTkButton(
            popup,
            text="Simpan",
            height=40,
            command=simpan
        ).pack(fill="x", padx=35, pady=15)

    # =========================
    # HAPUS BARANG
    # =========================

    def hapus_barang(self, barang):

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            f"Yakin ingin menghapus {barang['nama']}?"
        )

        if konfirmasi:
            self.data_barang.remove(barang)
            self.tampilkan_barang()

            messagebox.showinfo(
                "Berhasil",
                "Barang berhasil dihapus!"
            )
           
           
    # =========================
    # CEK EXPIRED
    # =========================
 
    def cek_status_expired(self, tanggal):

        hari_ini = datetime.now().date()

        tanggal_expired = datetime.strptime(
            tanggal, "%Y-%m-%d"
        ).date()

        selisih = (tanggal_expired - hari_ini).days

        if selisih < 0:
            return "Sudah Expired"

        elif selisih <= 30:
            return "Mendekati Expired"

        else:
            return "Aman"

    # =========================
    # HALAMAN KOSONG
    # =========================

    def label_kosong(self, teks):

        ctk.CTkLabel(
            self.content,
            text=teks + " - Dalam pengembangan",
            font=("Arial", 16)
        ).grid(row=1, column=0, pady=20)


if __name__ == "__main__":
    app = AplikasiKasir()
    app.mainloop()
