import random
import json
import os

def muat_data(nama_file):
    """Fungsi untuk memuat data dari file JSON dengan aman"""
    if not os.path.exists(nama_file):
        print(f"⚠️ Error: File '{nama_file}' tidak ditemukan!")
        return None
    
    try:
        # encoding='utf-8' sangat PENTING agar karakter Jepang terbaca
        with open(nama_file, 'r', encoding='utf-8') as file:
            return json.load(file)
    except Exception as e:
        print(f"⚠️ Error saat membaca file: {e}")
        return None

def kuis(nama_kategori, data_soal):
    """Logika utama permainan kuis"""
    # Mengubah dictionary menjadi list of tuples agar bisa di-shuffle
    daftar_soal = list(data_soal.items())
    random.shuffle(daftar_soal)
    
    skor = 0
    total_soal = len(daftar_soal)
    nomor = 1
    
    print(f"\n--- 🎌 MULAI KUIS: {nama_kategori.upper()} 🎌 ---")
    print(f"Total Soal: {total_soal}")
    print("Ketik 'exit' kapan saja untuk kembali ke menu utama.\n")

    for karakter, jawaban_kunci in daftar_soal:
        # Tampilkan soal
        print(f"Soal {nomor}/{total_soal}")
        tebakan = input(f"Bacaan dari '{karakter}' adalah: ").lower().strip()
        
        # Cek mau keluar atau lanjut
        if tebakan == 'exit':
            print("\nKuis dihentikan.")
            break
            
        # Logika Pengecekan Jawaban
        # Kita cek apakah input user ada di dalam kunci jawaban 
        # (berguna jika satu kanji punya beberapa cara baca yang dipisah koma)
        if tebakan == jawaban_kunci:
            print("✅ Benar!\n")
            skor += 1
        else:
            print(f"❌ Salah. Jawaban yang benar: {jawaban_kunci}\n")
        
        nomor += 1

    # Rekap Nilai
    if nomor > 1: # Hanya tampilkan jika minimal mengerjakan 1 soal
        persentase = (skor / (nomor - 1)) * 100
        print("-------------------------------")
        print(f"🏁 Skor Akhir: {skor} dari {nomor-1} soal")
        print(f"📊 Nilai: {persentase:.1f}")
        print("-------------------------------")

def main():
    while True:
        print("\n===  PROGRAM BELAJAR BAHASA JEPANG (N5)  ===")
        print("1. Latihan Hiragana")
        print("2. Latihan Katakana")
        print("3. Latihan Kanji N5")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ")
        
        data = {}
        nama_kategori = ""

        if pilihan == "1":
            data = muat_data("hiragana.json")
            nama_kategori = "Hiragana"
        elif pilihan == "2":
            data = muat_data("katakana.json")
            nama_kategori = "Katakana"
        elif pilihan == "3":
            data = muat_data("kanji_n5.json")
            nama_kategori = "Kanji N5"
        elif pilihan == "4":
            print("お疲れ様でした (Otsukaresama deshita)!")
            break
        else:
            print("Pilihan tidak valid, coba lagi.")
            continue
            
        # Jika data berhasil dimuat, jalankan kuis
        if data:
            kuis(nama_kategori, data)

if __name__ == "__main__":
    main()