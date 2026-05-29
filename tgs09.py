def cek_spam(email_teks):
    # 1. Daftar kata kunci spam (menggunakan Set)
    kata_kunci_spam = {"promo", "diskon", "hadiah", "gratis", "menang"}
    
    # 2. Membersihkan dan memecah teks email menjadi kata-kata tunggal
    # Mengubah ke huruf kecil (lowercase) agar pencarian tidak sensitif huruf besar/kecil
    kata_email = set(email_teks.lower().split())
    
    # 3. Mencari irisan (intersection) antara kata di email dengan kata kunci spam
    kata_mencurigakan = kata_email.intersection(kata_kunci_spam)
    
    # 4. Menentukan hasil analisis
    print("=== Hasil Analisis Email ===")
    if kata_mencurigakan:
        print(f"STATUS: SANGAT MUNGKIN SPAM!")
        print(f"Kata kunci spam yang ditemukan: {list(kata_mencurigakan)}")
    else:
        print("STATUS: Email Bersih (Bukan Spam).")
    print("============================\n")

# --- UJI COBA PROGRAM ---

# Contoh 1: Email yang mengandung kata spam
email_1 = "Halo selamat pagi! Anda mendapatkan HADIAH menarik dan diskon besar hari ini."
print(f"Isi Email 1: '{email_1}'")
cek_spam(email_1)

# Contoh 2: Email normal (bukan spam)
email_2 = "Halo Budi, jangan lupa besok pagi kita ada rapat koordinasi proyek jam 9."
print(f"Isi Email 2: '{email_2}'")
cek_spam(email_2)
