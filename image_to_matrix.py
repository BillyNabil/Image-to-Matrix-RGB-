import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import numpy as np
import os

class ImageToMatrixApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Konversi Gambar ke Matriks RGB")
        self.root.geometry("1200x700")
        
        # Variables
        self.image_path = None
        self.original_image = None
        self.display_image = None
        self.rgb_matrix = None
        self.scale_factor = 1.0  # Track image scaling
        self.display_offset_x = 0
        self.display_offset_y = 0
        
        # Configure grid weights for responsive layout
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="Aplikasi Konversi Gambar ke Matriks RGB", 
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        title_label.grid(row=0, column=0, sticky="ew")
        
        # Main container
        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_rowconfigure(2, weight=1)
        
        # Pixel info frame (hover information)
        info_frame = tk.Frame(main_frame, bg="#34495e", relief=tk.RAISED, bd=2)
        info_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        # Pixel coordinates label
        self.pixel_coord_label = tk.Label(
            info_frame,
            text="Koordinat: -",
            font=("Arial", 11, "bold"),
            bg="#34495e",
            fg="white",
            padx=15,
            pady=8
        )
        self.pixel_coord_label.pack(side=tk.LEFT)
        
        # RGB values label
        self.pixel_rgb_label = tk.Label(
            info_frame,
            text="RGB: -",
            font=("Arial", 11, "bold"),
            bg="#34495e",
            fg="white",
            padx=15,
            pady=8
        )
        self.pixel_rgb_label.pack(side=tk.LEFT)
        
        # Color preview box
        self.color_preview_canvas = tk.Canvas(
            info_frame,
            width=80,
            height=30,
            bg="white",
            highlightthickness=2,
            highlightbackground="#2c3e50"
        )
        self.color_preview_canvas.pack(side=tk.LEFT, padx=15)
        
        # Hex color label
        self.pixel_hex_label = tk.Label(
            info_frame,
            text="HEX: -",
            font=("Arial", 11, "bold"),
            bg="#34495e",
            fg="white",
            padx=15,
            pady=8
        )
        self.pixel_hex_label.pack(side=tk.LEFT)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg="#ecf0f1")
        button_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        # Buttons
        upload_btn = tk.Button(
            button_frame,
            text="📁 Upload Gambar",
            command=self.upload_image,
            bg="#3498db",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        upload_btn.pack(side=tk.LEFT, padx=5)
        
        export_btn = tk.Button(
            button_frame,
            text="💾 Export Matriks",
            command=self.export_matrix,
            bg="#27ae60",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        export_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_all,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Left panel - Image Preview
        left_frame = tk.LabelFrame(
            main_frame,
            text="Preview Gambar",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50",
            relief=tk.RIDGE,
            bd=2
        )
        left_frame.grid(row=2, column=0, sticky="nsew", padx=(0, 5))
        left_frame.grid_rowconfigure(0, weight=1)
        left_frame.grid_columnconfigure(0, weight=1)
        
        # Image canvas with scrollbar
        self.image_canvas = tk.Canvas(left_frame, bg="white")
        v_scrollbar = tk.Scrollbar(left_frame, orient=tk.VERTICAL, command=self.image_canvas.yview)
        h_scrollbar = tk.Scrollbar(left_frame, orient=tk.HORIZONTAL, command=self.image_canvas.xview)
        
        self.image_canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.image_canvas.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        # Label for image info
        self.image_info_label = tk.Label(
            left_frame,
            text="Belum ada gambar",
            font=("Arial", 10),
            bg="white",
            fg="#7f8c8d"
        )
        self.image_info_label.grid(row=2, column=0, columnspan=2, pady=5)
        
        # Right panel - Matrix Display
        right_frame = tk.LabelFrame(
            main_frame,
            text="Matriks RGB",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50",
            relief=tk.RIDGE,
            bd=2
        )
        right_frame.grid(row=2, column=1, sticky="nsew", padx=(5, 0))
        right_frame.grid_rowconfigure(0, weight=1)
        right_frame.grid_columnconfigure(0, weight=1)
        
        # Matrix text area with scrollbar
        self.matrix_text = scrolledtext.ScrolledText(
            right_frame,
            wrap=tk.NONE,
            font=("Courier New", 9),
            bg="#f8f9fa",
            fg="#2c3e50"
        )
        self.matrix_text.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        
        # Horizontal scrollbar for matrix
        h_scroll = tk.Scrollbar(right_frame, orient=tk.HORIZONTAL, command=self.matrix_text.xview)
        h_scroll.grid(row=1, column=0, sticky="ew", padx=5)
        self.matrix_text.configure(xscrollcommand=h_scroll.set)
        
        # Status bar
        self.status_label = tk.Label(
            self.root,
            text="Status: Siap",
            font=("Arial", 10),
            bg="#34495e",
            fg="white",
            anchor="w",
            padx=10,
            pady=5
        )
        self.status_label.grid(row=2, column=0, sticky="ew")
    
    def upload_image(self):
        """Upload and process image"""
        file_path = filedialog.askopenfilename(
            title="Pilih Gambar",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.image_path = file_path
                self.original_image = Image.open(file_path)
                
                # Display image
                self.display_image_preview()
                
                # Convert to matrix
                self.convert_to_matrix()
                
                self.status_label.config(text=f"Status: Gambar berhasil dimuat - {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal memuat gambar:\n{str(e)}")
                self.status_label.config(text="Status: Error memuat gambar")
    
    def display_image_preview(self):
        """Display image in canvas"""
        if self.original_image:
            # Resize image if too large (maintain aspect ratio)
            display_img = self.original_image.copy()
            max_width, max_height = 550, 550
            
            # Get original dimensions
            width, height = display_img.size
            
            # Calculate scaling factor
            self.scale_factor = min(max_width/width, max_height/height, 1)
            new_width = int(width * self.scale_factor)
            new_height = int(height * self.scale_factor)
            
            if self.scale_factor < 1:
                display_img = display_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            self.display_image = ImageTk.PhotoImage(display_img)
            
            # Clear canvas and display image
            self.image_canvas.delete("all")
            self.image_canvas.create_image(0, 0, anchor=tk.NW, image=self.display_image, tags="image")
            
            # Update canvas scroll region
            self.image_canvas.config(scrollregion=self.image_canvas.bbox("all"))
            
            # Bind mouse motion event for hover effect
            self.image_canvas.bind("<Motion>", self.on_mouse_hover)
            self.image_canvas.bind("<Leave>", self.on_mouse_leave)
            
            # Update info label
            self.image_info_label.config(
                text=f"Ukuran: {width}x{height} pixels | Mode: {self.original_image.mode}"
            )
    
    def convert_to_matrix(self):
        """Convert image to RGB matrix"""
        if self.original_image:
            try:
                # Convert image to RGB if not already
                img_rgb = self.original_image.convert('RGB')
                
                # Convert to numpy array
                self.rgb_matrix = np.array(img_rgb)
                
                # Display matrix in text widget
                self.display_matrix()
                
            except Exception as e:
                messagebox.showerror("Error", f"Gagal mengkonversi ke matriks:\n{str(e)}")
    
    def display_matrix(self):
        """Display RGB matrix in text widget"""
        if self.rgb_matrix is not None:
            self.matrix_text.delete(1.0, tk.END)
            
            height, width, channels = self.rgb_matrix.shape
            
            # Header information
            header = f"{'='*60}\n"
            header += f"MATRIKS RGB - Dimensi: {height}x{width}x{channels}\n"
            header += f"Tinggi/Y (Baris): {height} pixels | Lebar/X (Kolom): {width} pixels\n"
            header += f"{'='*60}\n\n"
            self.matrix_text.insert(tk.END, header)
            
            # Display matrix data
            # For large images, show sample or full matrix based on size
            if height * width > 10000:  # If more than 100x100 pixels
                response = messagebox.askyesno(
                    "Gambar Besar",
                    f"Gambar memiliki {height}x{width} pixels.\n"
                    "Menampilkan semua data mungkin memakan waktu.\n\n"
                    "Tampilkan semua data?"
                )
                if not response:
                    # Show sample (first 50x50)
                    sample_height = min(50, height)
                    sample_width = min(50, width)
                    self.matrix_text.insert(tk.END, f"Menampilkan sample {sample_height}x{sample_width} pixels pertama:\n")
                    self.matrix_text.insert(tk.END, f"(dari total {height} baris x {width} kolom)\n\n")
                    sample_matrix = self.rgb_matrix[:sample_height, :sample_width]
                    self._write_matrix_data(sample_matrix)
                    return
            
            self._write_matrix_data(self.rgb_matrix)
    
    def _write_matrix_data(self, matrix):
        """Helper function to write matrix data"""
        height, width, _ = matrix.shape
        
        # Write column headers (pixel positions)
        header_text = "         "  # Space for row labels
        for x in range(width):
            header_text += f"  X={x:3d}      "
        self.matrix_text.insert(tk.END, header_text + "\n")
        
        # Write separator line
        separator = "         " + "─" * (width * 13) + "\n"
        self.matrix_text.insert(tk.END, separator)
        
        # Write matrix data with row labels
        for y in range(height):
            row_text = f"Y={y:3d} | "
            for x in range(width):
                r, g, b = matrix[y, x]
                row_text += f"[{r:3d},{g:3d},{b:3d}] "
            
            self.matrix_text.insert(tk.END, row_text + "\n")
            
            # Update every 100 rows for responsiveness
            if y % 100 == 0:
                self.root.update_idletasks()
    
    def export_matrix(self):
        """Export matrix to file"""
        if self.rgb_matrix is None:
            messagebox.showwarning("Peringatan", "Tidak ada matriks untuk di-export!")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Simpan Matriks",
            defaultextension=".txt",
            filetypes=[
                ("Text files", "*.txt"),
                ("CSV files", "*.csv"),
                ("NumPy files", "*.npy"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                ext = os.path.splitext(file_path)[1].lower()
                
                if ext == '.npy':
                    # Save as NumPy array
                    np.save(file_path, self.rgb_matrix)
                elif ext == '.csv':
                    # Save as CSV (flattened)
                    height, width, _ = self.rgb_matrix.shape
                    with open(file_path, 'w') as f:
                        f.write("Y,X,R,G,B\n")
                        for y in range(height):
                            for x in range(width):
                                r, g, b = self.rgb_matrix[y, x]
                                f.write(f"{y},{x},{r},{g},{b}\n")
                else:
                    # Save as text
                    with open(file_path, 'w', encoding='utf-8') as f:
                        height, width, channels = self.rgb_matrix.shape
                        f.write(f"{'='*60}\n")
                        f.write(f"MATRIKS RGB - Dimensi: {height}x{width}x{channels}\n")
                        f.write(f"Tinggi (Y): {height} pixels | Lebar (X): {width} pixels\n")
                        f.write(f"{'='*60}\n\n")
                        
                        # Write column headers
                        header_text = "         "
                        for x in range(width):
                            header_text += f"  X={x:3d}      "
                        f.write(header_text + "\n")
                        
                        # Write separator
                        separator = "         " + "─" * (width * 13) + "\n"
                        f.write(separator)
                        
                        # Write matrix data
                        for y in range(height):
                            f.write(f"Y={y:3d} | ")
                            for x in range(width):
                                r, g, b = self.rgb_matrix[y, x]
                                f.write(f"[{r:3d},{g:3d},{b:3d}] ")
                            f.write("\n")
                
                messagebox.showinfo("Sukses", f"Matriks berhasil di-export ke:\n{file_path}")
                self.status_label.config(text=f"Status: Matriks di-export ke {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal meng-export matriks:\n{str(e)}")
    
    def on_mouse_hover(self, event):
        """Handle mouse hover over image to show pixel info"""
        if self.rgb_matrix is None or self.original_image is None:
            return
        
        # Get canvas coordinates
        canvas_x = self.image_canvas.canvasx(event.x)
        canvas_y = self.image_canvas.canvasy(event.y)
        
        # Convert to image coordinates (accounting for scaling)
        img_x = int(canvas_x / self.scale_factor)
        img_y = int(canvas_y / self.scale_factor)
        
        # Check if coordinates are within image bounds
        height, width, _ = self.rgb_matrix.shape
        
        if 0 <= img_x < width and 0 <= img_y < height:
            # Get RGB values
            r, g, b = self.rgb_matrix[img_y, img_x]
            
            # Update labels
            self.pixel_coord_label.config(text=f"Koordinat: X={img_x}, Y={img_y}")
            self.pixel_rgb_label.config(text=f"RGB: [{r}, {g}, {b}]")
            
            # Convert to hex
            hex_color = f"#{r:02x}{g:02x}{b:02x}"
            self.pixel_hex_label.config(text=f"HEX: {hex_color.upper()}")
            
            # Update color preview
            self.color_preview_canvas.delete("all")
            self.color_preview_canvas.create_rectangle(
                0, 0, 80, 30,
                fill=hex_color,
                outline=""
            )
            
            # Add text contrast for visibility
            brightness = (r * 299 + g * 587 + b * 114) / 1000
            text_color = "white" if brightness < 128 else "black"
            self.color_preview_canvas.create_text(
                40, 15,
                text="Preview",
                fill=text_color,
                font=("Arial", 9, "bold")
            )
        else:
            self.on_mouse_leave(None)
    
    def on_mouse_leave(self, event):
        """Reset pixel info when mouse leaves image"""
        self.pixel_coord_label.config(text="Koordinat: -")
        self.pixel_rgb_label.config(text="RGB: -")
        self.pixel_hex_label.config(text="HEX: -")
        self.color_preview_canvas.delete("all")
        self.color_preview_canvas.create_rectangle(
            0, 0, 80, 30,
            fill="white",
            outline=""
        )
    
    def clear_all(self):
        """Clear all data"""
        self.image_path = None
        self.original_image = None
        self.display_image = None
        self.rgb_matrix = None
        self.scale_factor = 1.0
        
        self.image_canvas.delete("all")
        self.image_canvas.unbind("<Motion>")
        self.image_canvas.unbind("<Leave>")
        
        self.matrix_text.delete(1.0, tk.END)
        self.image_info_label.config(text="Belum ada gambar")
        self.status_label.config(text="Status: Siap")
        
        # Reset pixel info display
        self.on_mouse_leave(None)

def main():
    root = tk.Tk()
    app = ImageToMatrixApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
