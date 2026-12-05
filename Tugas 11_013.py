# ========================================================================================
# Topik : String Manipulation, Text Processing, Dictionary, Set, Function & Error Handling
# Program: CLI Pemroses Ulasan Pengguna Aplikasi (NLP Preprocessing)
# =========================================================================================

# ===== Variabel Global =====
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

database_ulasan = []  # List penyimpanan ulasan bersih

# ===== Fungsi Pendukung =====
def bersihkan_teks(teks):
    """Strip, lowercase, dan hapus tanda baca ! ? . ,"""
    teks = teks.strip().lower()
    for tanda in ["!", "?", ".", ","]:
        teks = teks.replace(tanda, "")
    return teks.strip()

def ambil_semua_kata():
    """Gabungkan semua ulasan menjadi satu string, lalu pecah jadi daftar kata."""
    teks_gabungan = " ".join(database_ulasan)
    return teks_gabungan.split()

# ===== Fitur 1 =====
def input_ulasan():
    print("\n--- Input & Validasi Ulasan ---")
    try:
        mentah = input("Masukkan kalimat ulasan: ")
        bersih = bersihkan_teks(mentah)

        if bersih == "":
            raise ValueError("Ulasan kosong setelah dibersihkan. Data tidak disimpan.")

        database_ulasan.append(bersih)
        print(f"Berhasil disimpan: \"{bersih}\"")
        print(f"Total ulasan tersimpan: {len(database_ulasan)}")
    except ValueError as e:
        print(f"[ERROR] {e}")
    except (EOFError, KeyboardInterrupt):
        print("\n[ERROR] Input dibatalkan.")

# ===== Fitur 2 =====
def analisis_sentimen():
    print("\n--- Analisis Sentimen ---")
    if not database_ulasan:
        print("[ERROR] Belum ada ulasan. Silakan input ulasan terlebih dahulu (menu 1).")
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in database_ulasan:
        for kata in ulasan.split():
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1

    print(f"Skor positif: {skor_positif}")
    print(f"Skor negatif: {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Ulasan cenderung NEGATIF")
    else:
        print("Ulasan cenderung NETRAL (skor positif dan negatif sama)")

# ===== Fitur 3 =====
def frekuensi_kata():
    print("\n--- Kata Paling Sering Muncul ---")
    if not database_ulasan:
        print("[ERROR] Belum ada ulasan. Silakan input ulasan terlebih dahulu (menu 1).")
        return

    daftar_kata = ambil_semua_kata()

    frekuensi = {}
    for kata in daftar_kata:
        frekuensi[kata] = frekuensi.get(kata, 0) + 1

    terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    print("Top 3 Kata Terpopuler:")
    for peringkat, (kata, jumlah) in enumerate(terurut[:3], start=1):
        print(f"{peringkat}. '{kata}' -> {jumlah} kali")

# ===== Fitur 4 =====
def cek_keunikan_kata():
    print("\n--- Cek Keunikan Kata ---")
    if not database_ulasan:
        print("[ERROR] Belum ada ulasan. Silakan input ulasan terlebih dahulu (menu 1).")
        return

    daftar_kata = ambil_semua_kata()
    print(f"Total jumlah kata      : {len(daftar_kata)}")
    print(f"Total jumlah kata unik : {len(set(daftar_kata))}")

# ===== Fitur 5 & Menu =====
def tampilkan_menu():
    print("\n===== MENU UTAMA - ANALISIS ULASAN =====")
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")

def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = input("Pilih menu (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan. Sampai jumpa!")
            break

        if pilihan == "1":
            input_ulasan()
        elif pilihan == "2":
            analisis_sentimen()
        elif pilihan == "3":
            frekuensi_kata()
        elif pilihan == "4":
            cek_keunikan_kata()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("[ERROR] Pilihan tidak valid. Masukkan angka 1-5.")

# ===== Jalankan Program =====
if __name__ == "__main__":
    main()    