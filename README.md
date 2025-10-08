# Aplikasi Konversi Gambar ke Matriks RGB

Aplikasi Python dengan GUI untuk mengkonversi gambar menjadi matriks RGB dengan preview visual.

## Fitur

- 📁 Upload gambar (PNG, JPG, JPEG, BMP, GIF, TIFF)
- 🖼️ Preview gambar di panel kiri
- 📊 Tampilan matriks RGB di panel kanan
- 💾 Export matriks ke berbagai format (TXT, CSV, NPY)
- 🎨 Interface yang user-friendly dengan Tkinter
- 📏 Informasi dimensi dan ukuran gambar

## Instalasi

1. Pastikan Python 3.7+ sudah terinstall
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Cara Menggunakan

1. Jalankan aplikasi:

```bash
python image_to_matrix.py
```

2. Klik tombol **"📁 Upload Gambar"** untuk memilih gambar
3. Preview gambar akan muncul di panel kiri
4. Matriks RGB akan ditampilkan di panel kanan dengan format:
   ```
   Row 0: [255,255,255] [255,255,255] ...
   Row 1: [128,128,128] [255,0,0] ...
   ```
5. Klik **"💾 Export Matriks"** untuk menyimpan matriks ke file
6. Klik **"🗑️ Clear"** untuk membersihkan tampilan

## Format Export

- **TXT**: Format text readable dengan informasi lengkap
- **CSV**: Format CSV dengan kolom Y,X,R,G,B
- **NPY**: Format NumPy array untuk processing lebih lanjut

## Struktur Matriks

Setiap pixel direpresentasikan sebagai array [R, G, B] dengan nilai 0-255:
- R (Red): Nilai merah
- G (Green): Nilai hijau  
- B (Blue): Nilai biru

## Requirements

- Python 3.7+
- Pillow (PIL)
- NumPy
- Tkinter (biasanya sudah include dalam Python)

## Screenshot

Aplikasi menampilkan:
- Panel kiri: Preview gambar dengan scrollbar
- Panel kanan: Matriks RGB dalam format text
- Status bar di bawah untuk informasi status

## Catatan

Untuk gambar yang besar (>100x100 pixels), aplikasi akan menanyakan apakah Anda ingin menampilkan semua data atau hanya sample 50x50 pixels untuk performa yang lebih baik.
