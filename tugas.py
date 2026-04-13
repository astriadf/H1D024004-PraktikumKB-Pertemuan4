# Nama  : Astria Dina Fitri
# NIM   : H1D024004
# Shift KRS : G
# Shift War : D

# ==============================================================
# KNOWLEDGE BASE
# Berisi data kerusakan beserta gejala dan solusinya
# ==============================================================

KNOWLEDGE_BASE = {

    "K01": {                                                         # Kode kerusakan 01
        "nama"  : "RAM Rusak / Bermasalah",                          # Nama jenis kerusakan
        "gejala": {"G01", "G02", "G03", "G04"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Matikan komputer dan cabut RAM dari slotnya.\n"      # Langkah pertama perbaikan
            "2. Bersihkan pin kuning RAM dengan penghapus pensil.\n" # Cara membersihkan konektor RAM
            "3. Pasang kembali dan coba nyalakan.\n"                 # Uji pemasangan ulang
            "4. Jika masih bermasalah, coba RAM di slot berbeda.\n"  # Cek kemungkinan slot rusak
            "5. Jika tetap gagal, RAM kemungkinan harus diganti."    # Solusi akhir jika gagal semua
        ),
    },

    "K02": {                                                         # Kode kerusakan 02
        "nama"  : "Overheat (Prosesor Terlalu Panas)",               # Nama jenis kerusakan
        "gejala": {"G05", "G06", "G07", "G08"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Matikan komputer, biarkan dingin 15-20 menit.\n"     # Hentikan penggunaan dulu
            "2. Bersihkan kipas dan heatsink dari debu.\n"           # Debu adalah penyebab utama overheat
            "3. Ganti thermal paste pada prosesor.\n"                # Pasta pendingin kering memperburuk suhu
            "4. Pastikan ventilasi casing tidak terhalang.\n"        # Sirkulasi udara harus lancar
            "5. Pertimbangkan menambah kipas tambahan di casing."    # Solusi jangka panjang
        ),
    },

    "K03": {                                                         # Kode kerusakan 03
        "nama"  : "Hardisk Corrupt / Bermasalah",                    # Nama jenis kerusakan
        "gejala": {"G09", "G10", "G11", "G12"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Jalankan CHKDSK (Windows) atau fsck (Linux).\n"      # Perintah cek dan perbaiki disk
            "2. Backup data penting sesegera mungkin.\n"             # Prioritas utama: selamatkan data
            "3. Coba defragmentasi hardisk (khusus HDD).\n"          # Optimalkan struktur data di HDD
            "4. Jika bad sector banyak, segera ganti hardisk.\n"     # Bad sector tanda hardisk kritis
            "5. Pertimbangkan upgrade ke SSD."                       # SSD lebih andal dari HDD
        ),
    },

    "K04": {                                                         # Kode kerusakan 04
        "nama"  : "VGA / Kartu Grafis Bermasalah",                   # Nama jenis kerusakan
        "gejala": {"G13", "G14", "G15", "G16"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Update atau reinstall driver VGA.\n"                 # Driver lama/korup bisa sebabkan masalah
            "2. Bersihkan slot PCIe dan pin VGA dari debu.\n"        # Koneksi kotor = sinyal buruk
            "3. Pastikan kabel daya VGA terpasang benar.\n"          # Cek konektor PCIe 6/8-pin
            "4. Coba VGA di komputer lain untuk konfirmasi.\n"       # Isolasi masalah: VGA atau motherboard
            "5. Jika VGA rusak, perlu diganti atau diservis."        # Langkah terakhir
        ),
    },

    "K05": {                                                         # Kode kerusakan 05
        "nama"  : "Power Supply (PSU) Lemah / Rusak",                # Nama jenis kerusakan
        "gejala": {"G17", "G18", "G19", "G20"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Periksa semua kabel daya, pastikan terpasang.\n"     # Cek koneksi fisik terlebih dahulu
            "2. Ukur tegangan output PSU dengan multimeter.\n"       # Deteksi tegangan tidak stabil
            "3. Lepas perangkat tidak perlu untuk kurangi beban.\n"  # Kurangi konsumsi daya
            "4. Jika sering mati mendadak, segera ganti PSU.\n"      # PSU tidak stabil = bahaya komponen lain
            "5. Pilih PSU baru dengan watt yang cukup."              # Watt PSU harus sesuai kebutuhan sistem
        ),
    },

    "K06": {                                                         # Kode kerusakan 06
        "nama"  : "Motherboard Bermasalah",                          # Nama jenis kerusakan
        "gejala": {"G21", "G22", "G23", "G24"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Periksa kondisi kapasitor (tidak kembung/bocor).\n"  # Kapasitor rusak tanda mobo bermasalah
            "2. Reset BIOS: lepas baterai CMOS selama 10 menit.\n"   # Mengembalikan pengaturan BIOS ke default
            "3. Pastikan konektor 24-pin dan CPU 8-pin benar.\n"     # Koneksi daya ke motherboard harus kencang
            "4. Bawa ke teknisi untuk cek lebih mendalam.\n"         # Butuh alat khusus untuk diagnosa lanjut
            "5. Jika kerusakan parah, motherboard perlu diganti."    # Solusi akhir jika tidak bisa diperbaiki
        ),
    },

    "K07": {                                                         # Kode kerusakan 07
        "nama"  : "Infeksi Virus / Malware",                         # Nama jenis kerusakan
        "gejala": {"G25", "G26", "G27", "G28"},                      # Set kode gejala yang terkait
        "solusi": (
            "1. Jalankan full scan dengan antivirus terpercaya.\n"   # Scan menyeluruh dulu
            "2. Boot dari USB antivirus untuk offline scan.\n"       # Deteksi virus yang bersembunyi di OS
            "3. Hapus program mencurigakan di Task Manager.\n"       # Matikan proses berbahaya secara manual
            "4. Update OS dan semua software ke versi terbaru.\n"    # Patch keamanan menutup celah virus
            "5. Jika parah, backup data lalu install ulang OS."      # Solusi paling bersih jika infeksi parah
        ),
    },
}


# ==============================================================
# DAFTAR GEJALA
# Pemetaan kode gejala ke deskripsi teks yang ditampilkan ke user
# ==============================================================

DAFTAR_GEJALA = {
    # ---------- Gejala RAM (G01-G04) ----------
    "G01": "Komputer sering Blue Screen of Death (BSOD)",           # Layar biru tiba-tiba = tanda RAM bermasalah
    "G02": "Komputer restart sendiri secara tiba-tiba",             # Restart mendadak tanpa perintah user
    "G03": "Muncul bunyi beep panjang saat menyalakan komputer",    # Bunyi POST error: RAM tidak terdeteksi
    "G04": "Program sering crash atau not responding",              # Aplikasi tiba-tiba berhenti/hang

    # ---------- Gejala Overheat (G05-G08) ----------
    "G05": "Komputer mati sendiri setelah beberapa menit dipakai",  # Thermal shutdown otomatis saat terlalu panas
    "G06": "Kipas berbunyi keras / berputar sangat kencang",        # Kipas kerja ekstra keras atasi panas
    "G07": "Suhu CPU terdeteksi sangat tinggi (>90 derajat C)",     # Suhu >90C berbahaya untuk prosesor
    "G08": "Performa sangat lambat saat beban berat",               # CPU throttling untuk kurangi panas

    # ---------- Gejala Hardisk (G09-G12) ----------
    "G09": "Komputer sangat lama saat booting",                     # Waktu booting panjang bisa tanda HDD lemah
    "G10": "Muncul suara 'klik-klik' dari dalam komputer",          # Suara klik = tanda fisik HDD rusak
    "G11": "File sering hilang atau corrupt sendiri",               # Data rusak/hilang tanpa sebab jelas
    "G12": "Sering muncul error 'disk not found'",                  # Sistem tidak bisa baca disk saat booting

    # ---------- Gejala VGA (G13-G16) ----------
    "G13": "Tampilan layar penuh artefak / kotak-kotak warna aneh", # Visual glitch = VGA gagal render gambar
    "G14": "Layar tiba-tiba blank saat menggunakan grafis berat",   # VGA overheat atau driver crash
    "G15": "Driver VGA sering crash (display driver stopped)",      # Error driver = VGA tidak stabil
    "G16": "Resolusi layar tidak bisa diubah ke resolusi tinggi",   # VGA tidak terdeteksi dengan benar

    # ---------- Gejala PSU (G17-G20) ----------
    "G17": "Komputer tidak mau menyala sama sekali",                # Tidak ada daya = PSU atau kabel bermasalah
    "G18": "Komputer mati mendadak tanpa peringatan saat dipakai",  # PSU tidak mampu suplai daya yang cukup
    "G19": "Lampu indikator power berkedip-kedip",                  # Sinyal tegangan tidak stabil dari PSU
    "G20": "USB dan perangkat lain tidak terdeteksi secara acak",   # Daya tidak konsisten ke port perangkat

    # ---------- Gejala Motherboard (G21-G24) ----------
    "G21": "Tidak ada tampilan apapun di monitor saat booting",     # Layar gelap total = POST gagal
    "G22": "Beberapa port (USB, audio) tiba-tiba tidak berfungsi",  # Komponen onboard motherboard mati
    "G23": "Jam/tanggal di komputer selalu reset ke default",       # Baterai CMOS habis atau IC RTC rusak
    "G24": "Komputer tidak bisa masuk BIOS / sering gagal POST",    # BIOS corrupt atau chip BIOS rusak

    # ---------- Gejala Virus (G25-G28) ----------
    "G25": "Komputer menjadi sangat lambat tanpa sebab jelas",      # Malware makan resource CPU/RAM background
    "G26": "Muncul iklan/popup yang tidak bisa ditutup",            # Adware atau browser hijacker aktif
    "G27": "Program aneh berjalan sendiri di Task Manager",         # Proses asing = tanda malware berjalan
    "G28": "File di komputer berubah nama atau tidak bisa dibuka",  # Tanda ransomware atau virus perusak file
}


# ==============================================================
# TAMPILAN / UI KONSOL
# Fungsi-fungsi untuk mencetak antarmuka teks ke layar
# ==============================================================

SEPARATOR = "=" * 62                                                    # Garis untuk pembatas utama
THIN_SEP  = "-" * 62                                                    # Garis untuk pembatas sekunder


def cetak_header():                                                     # Mencetak judul dan informasi program di bagian atas
    print(SEPARATOR)
    print("   SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER / LAPTOP")       # Judul program
    print("   Metode: Forward Chaining | Knowledge Base Dictionary")    # Info metode yang digunakan
    print(SEPARATOR)
    print()                                                             # Baris kosong sebagai jarak


def cetak_menu_gejala():                                               # Mencetak daftar gejala yang bisa dipilih user                                                
    print(THIN_SEP)
    print(f"  {'KODE':<6}  GEJALA")                                     # Header kolom tabel
    print(THIN_SEP)
    for kode, deskripsi in DAFTAR_GEJALA.items():                       # Iterasi semua gejala
        print(f"  [{kode}]  {deskripsi}")                               # Cetak tiap gejala dengan kodenya
    print(THIN_SEP)


def minta_input_gejala():                                               # Fungsi untuk meminta user memasukkan kode gejala yang dialami
    print("\n  Masukkan kode gejala yang dialami komputer Anda.")
    print("  Pisahkan dengan koma jika lebih dari satu.")               # Panduan format input
    print("  Contoh: G01,G05,G13")                                      # Contoh input yang benar
    print()

    raw = input("  >> Gejala Anda : ").strip().upper()                  # Baca input, hapus spasi, ubah huruf besar

    if not raw:                                                         # Jika user tidak mengisi apapun
        return set()                                                    # Kembalikan set kosong

    kode_input = {k.strip() for k in raw.split(",")}                    # Pecah input per koma, jadikan set
    valid      = kode_input & DAFTAR_GEJALA.keys()                      # Irisan: hanya kode yang ada di daftar
    invalid    = kode_input - DAFTAR_GEJALA.keys()                      # Kode yang tidak dikenali

    if invalid:                                                         # Jika ada kode tidak valid
        print(f"\n Kode tidak dikenali dan diabaikan: {', '.join(sorted(invalid))}")

    return valid                                                        # Kembalikan hanya kode gejala yang valid


# ==============================================================
# MESIN INFERENSI
# Mencocokkan fakta (gejala user) dengan setiap rule di knowledge base, lalu hitung skor kecocokan masing-masing kerusakan
# ==============================================================

def inferensi(gejala_user: set) -> list:
    """
    Mencocokkan gejala user dengan setiap rule di knowledge base.
    Skor kecocokan = (gejala cocok / total gejala rule) x 100%.
    Kembalikan list hasil diurutkan dari skor tertinggi ke terendah.
    """
    hasil = []                                                      # Tampung semua hasil diagnosa

    for kode_k, data in KNOWLEDGE_BASE.items():                     # Loop tiap kerusakan di knowledge base
        gejala_rule  = data["gejala"]                               # Ambil set gejala milik kerusakan ini
        cocok        = gejala_user & gejala_rule                    # Hitung irisan: gejala yang sama-sama ada
        jumlah_cocok = len(cocok)                                   # Berapa banyak gejala yang cocok

        if jumlah_cocok == 0:                                       # Jika tidak ada satu pun yang cocok
            continue                                                # Lewati, lanjut ke kerusakan berikutnya

        skor_persen = (jumlah_cocok / len(gejala_rule)) * 100       # Hitung persentase kecocokan

        hasil.append({                                              # Simpan hasil ke dalam list
            "kode"       : kode_k,                                  # Kode kerusakan
            "nama"       : data["nama"],                            # Nama kerusakan
            "solusi"     : data["solusi"],                          # Teks solusi perbaikan
            "cocok"      : cocok,                                   # Set kode gejala yang cocok
            "jumlah"     : jumlah_cocok,                            # Jumlah gejala yang cocok
            "total_rule" : len(gejala_rule),                        # Total gejala dalam rule ini
            "skor"       : skor_persen,                             # Persentase kecocokan (0-100)
        })

    hasil.sort(key=lambda x: x["skor"], reverse=True)               # Urutkan: skor terbesar di posisi pertama
    return hasil                                                    # Kembalikan list hasil diagnosa


def tingkat_kepercayaan(skor: float) -> str:                        # Mengubah nilai skor (%) menjadi label kepercayaan yang mudah dibaca
    if skor >= 75:                                                   # >=75% → sangat yakin
        return "SANGAT TINGGI"
    elif skor >= 50:                                                 # 50-74% → cukup yakin
        return "TINGGI"
    elif skor >= 25:                                                 # 25-49% → agak yakin
        return "SEDANG"
    else:                                                            # <25% → kurang yakin
        return "RENDAH"


# ==============================================================
# OUTPUT HASIL DIAGNOSA
# Menampilkan semua kerusakan yang terdeteksi beserta solusinya
# ==============================================================

def tampilkan_hasil(hasil: list, gejala_user: set):                                     # Menampilkan hasil diagnosa
    print()
    print(SEPARATOR)
    print("   HASIL DIAGNOSA")                                                          # Judul bagian output
    print(SEPARATOR)

    # ---------- Jika tidak ada kerusakan yang cocok ----------
    if not hasil:
        print()
        print("  [!] Tidak ditemukan kerusakan yang cocok.")                            # Informasi tidak ada hasil
        print()
        print("  Saran:")
        print("  - Periksa kembali gejala yang dialami.")                               # Kemungkinan salah input
        print("  - Konsultasikan langsung dengan teknisi.")                             # Sarankan ke ahli jika tidak ada hasil
        print()
        print(SEPARATOR)
        return                                                                          # Hentikan fungsi di sini

    # ---------- Ringkasan gejala yang dimasukkan ----------
    print()
    print(f"  Gejala yang dimasukkan ({len(gejala_user)} gejala):")                     # Tampilkan jumlah gejala user
    for g in sorted(gejala_user):                                                       # Loop tiap kode gejala (urut abjad)
        print(f"    [{g}] {DAFTAR_GEJALA[g]}")                                          # Cetak kode + deskripsi gejala
    print()
    print(SEPARATOR)

    # ---------- Tampilkan tiap hasil diagnosa ----------
    for i, item in enumerate(hasil, start=1):                                                   # Loop hasil (urut skor tertinggi)
        label_conf = tingkat_kepercayaan(item["skor"])                                          # Konversi skor ke label kepercayaan
        print()
        print(f"  DIAGNOSA #{i}  |  Kepercayaan: {item['skor']:.1f}%  ({label_conf})")          # Header diagnosa
        print(THIN_SEP)
        print(f"  Jenis Kerusakan : {item['nama']}")                                            # Tampilkan nama kerusakan
        print(f"  Gejala Cocok    : {item['jumlah']} dari {item['total_rule']} gejala rule")    # Rasio kecocokan
        gejala_cocok_list = ", ".join(sorted(item["cocok"]))                                    # Gabungkan kode gejala cocok jadi string
        print(f"  Kode Gejala     : {gejala_cocok_list}")                                       # Tampilkan kode gejala yang match
        print()
        print("  SOLUSI YANG DISARANKAN:")                                                      # Sub-judul bagian solusi
        for baris in item["solusi"].split("\n"):                                                # Cetak tiap baris solusi satu per satu
            print(f"    {baris}")
        print()
        print(THIN_SEP)

    print()
    print("  * Diagnosa urut dari kemungkinan tertinggi ke terendah.")                  # Penjelasan urutan hasil
    print("  * Segera konsultasi ke teknisi jika masalah berlanjut.")                   # Peringatan untuk kasus serius
    print()
    print(SEPARATOR)


# ==============================================================
# MAIN PROGRAM
# ==============================================================

def main():                                                                 # Menjalankan program dalam loop hingga user memilih keluar
    while True:                                                             # Loop utama program
        cetak_header()                                                      # Tampilkan judul program
        cetak_menu_gejala()                                                 # Tampilkan daftar semua gejala

        gejala_user = minta_input_gejala()                                  # Ambil input gejala dari user

        if not gejala_user:                                                 # Jika input kosong atau tidak valid
            print("\n  [!] Tidak ada gejala valid yang dimasukkan.")        # Beri tahu user
        else:
            hasil = inferensi(gejala_user)                                  # Jalankan mesin inferensi
            tampilkan_hasil(hasil, gejala_user)                             # Tampilkan hasil diagnosa

        # ---------- Konfirmasi apakah ingin diagnosa ulang ----------
        print()
        lagi = input("  Ingin mendiagnosa lagi? (y/n) >> ").strip().lower()  # Baca pilihan user
        if lagi != "y":                                                      # Jika bukan 'y', keluar dari loop
            print()
            print("  Terima kasih telah menggunakan Sistem Pakar ini.")      # Penutup
            print(SEPARATOR)
            break                                                           # Hentikan loop, program selesai

        print("\n" * 2)                                                     # Beri jarak sebelum sesi baru


# ==============================================================
# ENTRY POINT
# main() hanya dijalankan jika file ini dieksekusi langsung, bukan saat diimport sebagai modul di file lain
# ==============================================================

if __name__ == "__main__":
    main()                                                                  # Mulai program