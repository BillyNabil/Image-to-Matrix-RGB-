# 🎨 Aplikasi Pengolahan Citra & Matriks RGB - Advanced

Aplikasi Python dengan GUI lengkap untuk pengolahan citra digital dan visualisasi matriks RGB dengan berbagai fitur image processing profesional.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![PIL](https://img.shields.io/badge/Image-Pillow-orange.svg)
![NumPy](https://img.shields.io/badge/Math-NumPy-red.svg)

## ✨ Fitur Utama

### 📁 File Operations
- **Upload Image 1** - Load gambar utama untuk diproses
- **Upload Image 2** - Load gambar kedua untuk operasi aritmatika/boolean
- **Reset** - Kembalikan ke gambar original
- **Export** - Simpan hasil pemrosesan

### 🎨 Color Operations
- **Invert** - Membalik warna gambar (negative)
- **Grayscale** - Konversi ke skala abu-abu
- **Brightness Control** - Slider untuk mengatur kecerahan (0.1x - 3.0x)

### ➕ Arithmetic Operations (Dua Gambar)
- **Add** - Penjumlahan dua citra
- **Subtract** - Pengurangan dua citra
- **Multiply** - Perkalian dua citra
- **Divide** - Pembagian dua citra
- **Blend** - Penggabungan dengan ratio 50:50

### 🔀 Boolean Operations
- **AND** - Operasi AND bitwise (dua gambar)
- **OR** - Operasi OR bitwise (dua gambar)
- **XOR** - Operasi XOR bitwise (dua gambar)
- **NOT** - Operasi NOT bitwise (satu gambar)

### 📐 Geometric Operations
- **Rotation** - Rotasi 90°, 180°, 270°
- **Flipping** - Horizontal flip & Vertical flip
- **Zooming** - Zoom in/out (50%, 150%, 200%)
- **Translation** - Translasi dengan koordinat X, Y

### 🎯 Real-time Features
- **Hover Info** - Informasi pixel real-time saat hover
  - Koordinat X, Y
  - Nilai RGB
  - Kode HEX
  - Preview warna
- **Live Matrix Update** - Matriks RGB update otomatis setelah setiap operasi
- **Live Image Preview** - Preview gambar update real-time

## 📦 Instalasi

### Requirements
```bash
pip install -r requirements.txt
```

### Dependencies
- Python 3.7+
- Pillow (PIL) - Image processing
- NumPy - Matrix operations
- Tkinter - GUI (biasanya sudah include dalam Python)

## 🚀 Cara Menggunakan

### 1. Jalankan Aplikasi
```bash
python image_to_matrix_advanced.py
```

### 2. Operasi Dasar
1. Klik **"Upload Image 1"** untuk load gambar utama
2. Preview gambar akan muncul di panel kiri
3. Matriks RGB otomatis ditampilkan di panel kanan
4. Hover mouse di atas gambar untuk lihat info pixel

### 3. Color Operations
- **Invert**: Klik tombol "Invert" untuk membalik warna
- **Grayscale**: Klik tombol "Grayscale" untuk konversi ke abu-abu
- **Brightness**: Geser slider untuk adjust kecerahan

### 4. Operasi Dua Gambar
1. Upload gambar pertama dengan **"Upload Image 1"**
2. Upload gambar kedua dengan **"Upload Image 2"**
3. Pilih operasi: Add, Subtract, Multiply, Divide, atau Blend
4. Gambar kedua akan otomatis di-resize sesuai gambar pertama

### 5. Boolean Operations
- **NOT**: Hanya perlu 1 gambar
- **AND/OR/XOR**: Perlu 2 gambar

### 6. Geometric Transformations
- **Rotate**: Klik 90°, 180°, atau 270°
- **Flip**: Pilih Horizontal atau Vertical
- **Zoom**: Klik 50%, 150%, atau 200%
- **Translate**: Masukkan nilai X dan Y, klik Apply

### 7. Reset & Export
- **Reset**: Kembalikan ke gambar original
- **Export**: Simpan hasil sebagai PNG atau JPG

## 🎨 Screenshot Fitur

### Layout Aplikasi
```
┌─────────────────────────────────────────────────────────────┐
│            🎨 Aplikasi Pengolahan Citra - Advanced          │
├──────────────────────┬──────────────────────────────────────┤
│  Control Panel       │  Pixel Information                   │
│  - File Operations   │  - Coordinates, RGB, HEX, Color      │
│  - Color Operations  ├──────────────────────────────────────┤
│  - Brightness        │                                      │
│  - Arithmetic Ops    │                                      │
│  - Boolean Ops       │         RGB Matrix Display           │
│  - Geometric Ops     │         (Auto-updates)               │
├──────────────────────┤                                      │
│                      │                                      │
│   Image Preview      │                                      │
│   (with hover info)  │                                      │
│                      │                                      │
└──────────────────────┴──────────────────────────────────────┘
│                      Status Bar                             │
└─────────────────────────────────────────────────────────────┘
```

## 📊 Format Matriks

Matriks RGB ditampilkan dengan format:
```
=============================================================
RGB MATRIX - Dimensions: 100x100x3
Height/Y (Rows): 100 pixels | Width/X (Columns): 100 pixels
=============================================================

           X= 0        X= 1        X= 2        X= 3    
         ────────────────────────────────────────────────
Y= 0 | [255,255,255] [255,255,255] [128,128,128] ...
Y= 1 | [255,  0,  0] [  0,255,  0] [  0,  0,255] ...
Y= 2 | [128,128,128] [200,100, 50] [100,150,200] ...
```

## 🔬 Penjelasan Operasi

### Operasi Aritmatika
- **Addition**: `Result = Image1 + Image2` (clipped to 0-255)
- **Subtraction**: `Result = Image1 - Image2` (clipped to 0-255)
- **Multiplication**: `Result = (Image1 × Image2) / 255`
- **Division**: `Result = (Image1 / (Image2 + 1)) × 255`
- **Blend**: `Result = Image1 × 0.5 + Image2 × 0.5`

### Operasi Boolean (Bitwise)
- **AND**: `Result = Image1 AND Image2` (bitwise)
- **OR**: `Result = Image1 OR Image2` (bitwise)
- **XOR**: `Result = Image1 XOR Image2` (bitwise)
- **NOT**: `Result = NOT Image` (bitwise inversion)

### Operasi Geometri
- **Rotation**: Rotasi dengan sudut tertentu, expand canvas
- **Flipping**: Mirror horizontal atau vertical
- **Zooming**: Scale up/down dengan interpolasi
- **Translation**: Perpindahan dengan offset X, Y

## 💡 Tips Penggunaan

1. **Untuk gambar besar**: Matriks akan menampilkan sample 30x30 pixels
2. **Reset sebelum operasi baru**: Untuk hasil yang konsisten
3. **Operasi dua gambar**: Gambar kedua otomatis di-resize
4. **Brightness slider**: Nilai 1.0 = original, <1.0 = darker, >1.0 = brighter
5. **Translation**: Gunakan nilai negatif untuk translate ke arah berlawanan

## 🎯 Use Cases

- 📚 **Pembelajaran**: Mahasiswa pengolahan citra
- 🔬 **Eksperimen**: Testing algoritma image processing
- 🎨 **Creative**: Manipulasi gambar dengan operasi matematis
- 📊 **Analisis**: Visualisasi matriks RGB dari gambar
- 🖼️ **Komparasi**: Membandingkan dua gambar dengan operasi boolean

## 🐛 Troubleshooting

### Error saat load gambar
- Pastikan file adalah format gambar valid (PNG, JPG, etc.)
- Check ukuran file tidak terlalu besar

### Operasi dua gambar tidak jalan
- Pastikan kedua gambar sudah di-upload
- Gambar kedua akan otomatis di-resize

### Matrix tidak update
- Coba reset dan load ulang gambar
- Pastikan operasi berhasil (lihat status bar)

## 📝 Changelog

### Version 2.0 (Advanced)
- ✅ Added Color Operations (Invert, Grayscale, Brightness)
- ✅ Added Arithmetic Operations (Add, Subtract, Multiply, Divide, Blend)
- ✅ Added Boolean Operations (AND, OR, XOR, NOT)
- ✅ Added Geometric Operations (Rotation, Flipping, Zooming, Translation)
- ✅ Real-time matrix update after operations
- ✅ Live image preview with hover info
- ✅ Support for dual image operations
- ✅ Enhanced UI with organized control panel

### Version 1.0 (Basic)
- ✅ Basic image to matrix conversion
- ✅ Hover pixel information
- ✅ Export matrix to file

## 👨‍💻 Developer

**Billy Nabil**
- GitHub: [@BillyNabil](https://github.com/BillyNabil)
- Email: billynabil.nb123@gmail.com

## 📄 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- PIL (Pillow) for image processing
- NumPy for matrix operations
- Tkinter for GUI framework

---

<div align="center">

**⭐ Star this repo if you find it helpful!**

Made with ❤️ for Image Processing Course

</div>
