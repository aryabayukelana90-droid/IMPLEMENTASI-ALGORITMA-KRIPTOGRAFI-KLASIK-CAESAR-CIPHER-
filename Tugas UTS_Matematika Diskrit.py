# ============================================
# PROGRAM KRIPTOGRAFI - CAESAR CIPHER
# Menampilkan proses per huruf secara detail
# ============================================

def caesar_encrypt_detail(teks, shift):
    print("\n" + "="*60)
    print("PROGRAM ENKRIPSI CAESAR CIPHER")
    print("="*60)
    print(f"Teks asli     : {teks}")
    print(f"Nilai shift   : {shift}")
    print("="*60)
    
    hasil_enkripsi = ""
    
    for huruf in teks:
        if huruf.isalpha():  # Hanya memproses huruf A-Z
            # STEP 1: Konversi huruf ke angka (A=0, B=1, ..., Z=25)
            if huruf.isupper():
                angka_awal = ord(huruf) - ord('A')
            else:
                angka_awal = ord(huruf) - ord('a')
            
            print(f"\n--- Memproses huruf: '{huruf}' ---")
            print(f"  Step 1: '{huruf}' → angka {angka_awal}")
            
            # STEP 2: Tambah shift
            angka_shift = angka_awal + shift
            print(f"  Step 2: {angka_awal} + {shift} = {angka_shift}")
            
            # STEP 3: Modulo 26
            angka_modulo = angka_shift % 26
            print(f"  Step 3: {angka_shift} mod 26 = {angka_modulo}")
            
            # STEP 4: Konversi angka ke huruf baru
            if huruf.isupper():
                huruf_baru = chr(angka_modulo + ord('A'))
            else:
                huruf_baru = chr(angka_modulo + ord('a'))
            print(f"  Step 4: angka {angka_modulo} → huruf '{huruf_baru}'")
            
            hasil_enkripsi += huruf_baru
        else:
            # Jika bukan huruf, biarkan tetap (spasi, angka, dll)
            print(f"\n--- '{huruf}' bukan huruf, tidak diubah ---")
            hasil_enkripsi += huruf
    
    print("\n" + "="*60)
    print(f"HASIL AKHIR ENKRIPSI: {hasil_enkripsi}")
    print("="*60)
    return hasil_enkripsi

# ========== INPUT DAN EKSEKUSI ==========
teks_input = input("Masukkan teks yang akan dienkripsi: ")
shift_input = int(input("Masukkan nilai shift (angka 1-25): "))

caesar_encrypt_detail(teks_input, shift_input)
