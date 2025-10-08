# 🎨 Advanced Image Processing & Matrix Converter

**Version 2.0** - Full-Featured Image Processing Application

Aplikasi Python dengan GUI untuk pengolahan citra dan konversi gambar menjadi matriks RGB dengan 15+ operasi image processing.

## ✨ Fitur Utama

### 📁 File Operations
- Upload gambar (PNG, JPG, JPEG, BMP, GIF, TIFF)
- Upload gambar kedua untuk operasi dual-image
- Export gambar hasil processing
- Export matriks ke berbagai format (TXT, CSV, NPY)
- Reset ke gambar original

### 🎨 Color Operations
- **Invert** - Efek negative
- **Grayscale** - Konversi ke skala abu-abu
- **Brightness** - Slider interaktif (0.1x - 3.0x)

### ➕ Arithmetic Operations (Dual Image)
- **Add** - Penjumlahan dua gambar
- **Subtract** - Pengurangan untuk deteksi perubahan
- **Multiply** - Perkalian pixel
- **Divide** - Pembagian pixel
- **Blend 50/50** - Penggabungan smooth

### � Boolean Operations (Bitwise)
- **AND** - Intersection
- **OR** - Union
- **XOR** - Exclusive OR
- **NOT** - Bitwise inversion

### 📐 Geometric Operations
- **Rotate** - 90°, 180°, 270°
- **Flip** - Horizontal & Vertical
- **Zoom** - 50%, 150%, 200%
- **Translate** - Custom X/Y offset

### 🖼️ Display Features
- Dual image preview (Image 1 & Image 2)
- Real-time matrix display dengan coordinate headers
- Hover pixel information (coordinates, RGB, HEX, color preview)
- Auto-update setelah setiap operasi

## Instalasi

1. Pastikan Python 3.7+ sudah terinstall
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 Cara Menggunakan

1. Jalankan aplikasi:

```bash
python image_to_matrix_advanced.py
```

2. **Single Image Operations** (Panel Kiri):
   - Klik **"📁 Upload Image 1"** untuk memilih gambar
   - Gunakan tombol Color Operations (Invert, Grayscale)
   - Adjust brightness dengan slider
   - Aplikasikan Geometric Operations (Rotate, Flip, Zoom, Translate)
   - Preview gambar di panel kiri bawah

3. **Dual Image Operations** (Panel Tengah):
   - Klik **"📁 Upload Image 2"** untuk gambar kedua
   - Pilih Arithmetic Operations (Add, Subtract, dll)
   - Atau gunakan Boolean Operations (AND, OR, XOR, NOT)
   - Image 2 otomatis di-resize sesuai Image 1

4. **View Results** (Panel Kanan):
   - Matrix RGB otomatis update setelah operasi
   - Hover mouse di preview untuk lihat info pixel
   - Tampil: Koordinat (X,Y), RGB values, HEX color, color preview

5. **Export**:
   - Klik **"💾 Export Image"** untuk save hasil processing
   - Klik **"� Export Matrix"** untuk save matriks (TXT/CSV/NPY)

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

## 🎨 UI Layout

```
┌─────────────────────┬─────────────────────┬──────────────────┐
│  LEFT PANEL         │  MIDDLE PANEL       │  RIGHT PANEL     │
│  Single Image Ops   │  Two Images Ops     │  Display         │
├─────────────────────┼─────────────────────┼──────────────────┤
│ • File Operations   │ • Upload Image 2    │ • Pixel Info     │
│ • Color Ops         │ • Arithmetic Ops    │ • RGB Matrix     │
│ • Brightness Slider │ • Boolean Ops       │ • Hover Details  │
│ • Geometric Ops     │                     │                  │
│ • Image 1 Preview   │ • Image 2 Preview   │ • Auto-update    │
└─────────────────────┴─────────────────────┴──────────────────┘
```

## 📖 Documentation

- **README.md** (this file) - Quick start guide
- **README_V2.md** - Detailed documentation dengan complete feature list
- **UPDATE_INFO.md** - Comprehensive update information & use cases

**👉 Untuk panduan lengkap, baca [README_V2.md](README_V2.md)**

## 💡 Use Case Examples

### Enhance Dark Photo
```
Upload → Brightness 1.8x → Export
```

### Detect Changes
```
Upload Image 1 → Upload Image 2 → Subtract → See differences
```

### Create Composite
```
Upload Image 1 → Upload Image 2 → Blend 50/50 → Export
```

## 🎓 Educational Value

Perfect untuk:
- ✅ Tugas Pengolahan Citra Digital
- ✅ Lab Computer Vision
- ✅ Memahami transformasi matrix
- ✅ Eksperimen image processing
- ✅ Visualisasi algoritma

## 📊 Version History

- **v2.0** (Current) - Advanced image processing dengan dual control panels
- **v1.0** - Basic image to matrix converter

## 🐛 Known Issues

- Large images (>100x100) show 30x30 matrix sample untuk performa
- Image 2 auto-resize dapat mengubah aspect ratio
- Translation operation menambahkan zero padding di edges

## 📞 Contact

**Developer**: Billy Nabil
- GitHub: [@BillyNabil](https://github.com/BillyNabil)
- Email: billynabil.nb123@gmail.com
- Repository: [Image-to-Matrix-RGB-](https://github.com/BillyNabil/Image-to-Matrix-RGB-)

## ⭐ Support

Jika project ini membantu:
- ⭐ Star repository ini
- 🐛 Report bugs di Issues
- 💡 Suggest features
- 📢 Share ke teman kuliah!

---

**Made with ❤️ for Pengolahan Citra Course**
