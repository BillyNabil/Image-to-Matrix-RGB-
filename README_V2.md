# 🎨 Aplikasi Pengolahan Citra & Matriks RGB - Advanced v2.0

Aplikasi Python dengan GUI lengkap untuk pengolahan citra digital dengan **2 Control Panel Terpisah** untuk operasi 1 gambar dan 2 gambar.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![PIL](https://img.shields.io/badge/Image-Pillow-orange.svg)
![NumPy](https://img.shields.io/badge/Math-NumPy-red.svg)

## 🎯 Layout Aplikasi Baru

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│              🎨 Aplikasi Pengolahan Citra & Matriks RGB - Advanced                  │
├────────────────────┬────────────────────┬────────────────────────────────────────────┤
│                    │                    │                                            │
│  LEFT PANEL        │  MIDDLE PANEL      │  RIGHT PANEL                               │
│  ════════════      │  ════════════      │  ════════════                              │
│                    │                    │                                            │
│ 🎛️ Single Image    │ 🎭 Two Images      │ 🎯 Pixel Information                       │
│   Operations       │   Operations       │ ─────────────────                          │
│ ───────────────    │ ───────────────    │ Coordinates: X, Y                          │
│                    │                    │ RGB: [R, G, B]                             │
│ 📁 File Ops        │ 📁 Second Image    │ HEX: #RRGGBB                               │
│  • Upload Image    │  • Upload Image 2  │ Color: [Preview Box]                       │
│  • Reset           │  • Status          │                                            │
│  • Export          │                    │ ────────────────────────────────────────   │
│                    │ ➕ Arithmetic Ops   │                                            │
│ 🎨 Color Ops       │  • Add             │                                            │
│  • Invert          │  • Subtract        │         📊 RGB Matrix Display              │
│  • Grayscale       │  • Multiply        │         ─────────────────────              │
│                    │  • Divide          │                                            │
│ 💡 Brightness      │  • Blend 50/50     │    Y= 0 | [255,255,255] [128,0,0] ...     │
│  [Slider: 0.1-3x]  │                    │    Y= 1 | [0,255,0] [0,0,255] ...         │
│                    │ 🔀 Boolean Ops     │    Y= 2 | [100,100,100] [200,50,0] ...    │
│ 📐 Geometric Ops   │  • AND             │    ...                                     │
│  • Rotate          │  • OR              │                                            │
│  • Flip            │  • XOR             │    (Auto-updates after operations)         │
│  • Zoom            │  • NOT (Image 1)   │                                            │
│  • Translate       │                    │                                            │
│                    │ ℹ️ Info:            │                                            │
│ ════════════       │ Operations between │                                            │
│                    │ Image 1 & Image 2  │                                            │
│ 🖼️ Image Preview   │                    │                                            │
│ ───────────────    │ ════════════       │                                            │
│                    │                    │                                            │
│                    │ 🖼️ Image 2 Preview │                                            │
│  [Main Image]      │ ───────────────    │                                            │
│  (Hover-enabled)   │                    │                                            │
│                    │  [Second Image]    │                                            │
│                    │                    │                                            │
│  Size: WxH         │  Size: WxH         │                                            │
│                    │                    │                                            │
└────────────────────┴────────────────────┴────────────────────────────────────────────┘
│                          📊 Status Bar: Ready                                        │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

## ✨ Keunggulan Layout Baru

### 🎯 **Organized by Function**
- **Left Panel**: Semua operasi yang hanya memerlukan 1 gambar
- **Middle Panel**: Semua operasi yang memerlukan 2 gambar
- **Right Panel**: Display matrix dan pixel information

### 🔄 **Clear Workflow**
1. Upload gambar di Left Panel
2. Jika perlu operasi 2 gambar, upload Image 2 di Middle Panel
3. Pilih operasi yang diinginkan
4. Lihat hasil di preview dan matrix di Right Panel

### 👀 **Visual Feedback**
- Preview Image 1 di Left Panel
- Preview Image 2 di Middle Panel (jika ada)
- Real-time matrix update di Right Panel
- Status indicator untuk Image 2 (✓ loaded / no image)

## 📦 Fitur Lengkap

### 📁 LEFT PANEL - Single Image Operations

#### File Operations
- **📂 Upload Image** - Load gambar utama
- **🔄 Reset** - Kembalikan ke original
- **💾 Export** - Simpan hasil

#### 🎨 Color Operations
- **🔄 Invert** - Negative image
- **⚫ Grayscale** - Convert to grayscale

#### 💡 Brightness Control
- Interactive slider (0.1x - 3.0x)
- Real-time preview
- Value display

#### 📐 Geometric Operations
- **🔄 Rotate**: 90°, 180°, 270°
- **↔️ Flip**: Horizontal, Vertical
- **🔍 Zoom**: 50%, 150%, 200%
- **📍 Translate**: X, Y coordinates

### 🎭 MIDDLE PANEL - Two Images Operations

#### Second Image Upload
- Upload button untuk Image 2
- Status indicator
- Auto-resize to match Image 1

#### ➕ Arithmetic Operations
- **➕ Add** - Image1 + Image2
- **➖ Subtract** - Image1 - Image2
- **✖️ Multiply** - Image1 × Image2
- **➗ Divide** - Image1 ÷ Image2
- **🎨 Blend 50/50** - Mix images

#### 🔀 Boolean Operations
- **AND** - Bitwise AND
- **OR** - Bitwise OR
- **XOR** - Bitwise XOR
- **NOT (Image 1)** - Bitwise NOT

#### Image Previews
- Image 1 preview di Left Panel
- Image 2 preview di Middle Panel

### 📊 RIGHT PANEL - Display

#### 🎯 Pixel Information (Hover)
- Coordinates (X, Y)
- RGB Values [R, G, B]
- HEX Color Code
- Color Preview Box

#### 📊 RGB Matrix
- Auto-update after operations
- Coordinate headers (X, Y)
- Sample display for large images
- Scrollable view

## 🚀 Quick Start Guide

### 1. Single Image Operations
```bash
1. Click "📂 Upload Image" (Left Panel)
2. Choose operation:
   - Invert colors
   - Convert to grayscale
   - Adjust brightness
   - Rotate/Flip/Zoom
   - Translate
3. See results in preview and matrix
4. Export if needed
```

### 2. Two Images Operations
```bash
1. Click "📂 Upload Image" (Left Panel)
2. Click "📂 Upload Image 2" (Middle Panel)
3. Choose arithmetic or boolean operation
4. Result appears in Image 1 preview
5. Matrix updates automatically
```

### 3. Hover Information
```bash
1. Move mouse over image preview
2. See pixel info in real-time:
   - Coordinates
   - RGB values
   - HEX color
   - Color preview
```

## 💡 Usage Tips

### ✅ DO's
- Upload Image 1 first before any operation
- Reset before starting new operations
- Use brightness slider for gradual adjustments
- Hover over pixels to inspect values

### ❌ DON'Ts
- Don't use 2-image operations without uploading both images
- Don't forget to reset if you want original image
- Don't zoom too much on large images (performance)

## 🎨 Operation Details

### Color Operations
```python
# Invert
Result = 255 - OriginalPixel

# Grayscale
Result = 0.299*R + 0.587*G + 0.114*B
```

### Arithmetic Operations
```python
# Add (with clipping)
Result = clip(Image1 + Image2, 0, 255)

# Subtract
Result = clip(Image1 - Image2, 0, 255)

# Multiply
Result = clip((Image1 * Image2) / 255, 0, 255)

# Divide
Result = clip((Image1 / (Image2 + 1)) * 255, 0, 255)

# Blend
Result = Image1 * 0.5 + Image2 * 0.5
```

### Boolean Operations
```python
# AND
Result = Image1 AND Image2 (bitwise)

# OR
Result = Image1 OR Image2 (bitwise)

# XOR
Result = Image1 XOR Image2 (bitwise)

# NOT
Result = NOT Image1 (bitwise inversion)
```

### Geometric Operations
```python
# Rotation
Result = Rotate(Image, angle, expand=True)

# Flip
Result = Mirror(Image, direction)

# Zoom
Result = Resize(Image, factor * size)

# Translation
Result[y+ty, x+tx] = Image[y, x]
```

## 📊 Matrix Format

```
=============================================================
RGB MATRIX - Dimensions: HxWx3
Height/Y (Rows): H pixels | Width/X (Columns): W pixels
=============================================================

           X= 0        X= 1        X= 2        X= 3    
         ────────────────────────────────────────────────
Y= 0 | [255,255,255] [255,255,255] [128,128,128] ...
Y= 1 | [255,  0,  0] [  0,255,  0] [  0,  0,255] ...
Y= 2 | [128,128,128] [200,100, 50] [100,150,200] ...
...

Note: For images >30x30, only 30x30 sample is displayed
```

## 🎯 Use Cases

| Use Case | Panel | Operations |
|----------|-------|------------|
| **Basic Editing** | Left | Invert, Grayscale, Brightness |
| **Geometric Transform** | Left | Rotate, Flip, Zoom, Translate |
| **Image Blending** | Middle | Add, Blend |
| **Image Comparison** | Middle | Subtract, XOR |
| **Mask Creation** | Middle | AND, OR |
| **Matrix Analysis** | Right | Hover, Matrix View |

## 🔧 Installation

### Requirements
```bash
pip install -r requirements.txt
```

### Dependencies
```txt
Pillow==10.0.0
numpy==1.24.3
```

## 📝 Changelog

### v2.0 - Dual Control Panel Layout
- ✅ **NEW**: Separated control panels (Single vs Two Images)
- ✅ **NEW**: Image 2 preview in middle panel
- ✅ **NEW**: Visual feedback for Image 2 status
- ✅ **IMPROVED**: Better organization and workflow
- ✅ **IMPROVED**: More intuitive UI layout
- ✅ **ENHANCED**: Emoji icons for better UX

### v1.0 - Initial Advanced Features
- ✅ Color operations (Invert, Grayscale, Brightness)
- ✅ Arithmetic operations (Add, Subtract, etc.)
- ✅ Boolean operations (AND, OR, XOR, NOT)
- ✅ Geometric operations (Rotate, Flip, Zoom, Translate)
- ✅ Real-time matrix update
- ✅ Hover pixel information

## 🎓 Educational Value

Perfect for:
- 📚 **Pengolahan Citra** course
- 🔬 **Computer Vision** experiments
- 🎨 **Digital Image Processing** learning
- 💻 **Algorithm testing** and visualization
- 📊 **Matrix operations** understanding

## 👨‍💻 Developer

**Billy Nabil**
- GitHub: [@BillyNabil](https://github.com/BillyNabil)
- LinkedIn: [nabilalfaros](https://linkedin.com/in/nabilalfaros)
- Email: billynabil.nb123@gmail.com
- Instagram: [@billynabil_](https://instagram.com/billynabil_)

## 📄 License

Educational use - Open Source

## 🙏 Credits

- **PIL (Pillow)** - Image processing library
- **NumPy** - Numerical operations
- **Tkinter** - GUI framework

---

<div align="center">

**⭐ If you find this helpful, please star the repository!**

Made with ❤️ for Image Processing Course | Semester 7

**🎨 Bringing Pixels to Life!**

</div>
