import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, Scale
from PIL import Image, ImageTk, ImageEnhance
import numpy as np
import os

class ImageProcessingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pengolahan Citra & Matriks RGB - Advanced")
        self.root.geometry("1400x800")
        
        # Variables
        self.image_path = None
        self.original_image = None
        self.current_image = None  # Image after processing
        self.display_image = None
        self.rgb_matrix = None
        self.scale_factor = 1.0
        
        # Second image for arithmetic operations
        self.image2_path = None
        self.original_image2 = None
        self.display_image2 = None
        self.scale_factor2 = 1.0
        
        # Configure grid weights
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="🎨 Aplikasi Pengolahan Citra & Matriks RGB - Advanced", 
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
        main_frame.grid_columnconfigure(2, weight=2)
        main_frame.grid_rowconfigure(1, weight=1)
        
        # Left Panel - Single Image Operations
        left_panel = tk.Frame(main_frame, bg="#ecf0f1")
        left_panel.grid(row=0, column=0, rowspan=2, sticky="nsew", padx=(0, 5))
        left_panel.grid_rowconfigure(2, weight=1)
        
        # === LEFT CONTROL PANEL - SINGLE IMAGE OPERATIONS ===
        control_frame_left = tk.LabelFrame(
            left_panel,
            text="🎛️ Single Image Operations",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        control_frame_left.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        control_frame_left.grid_columnconfigure(0, weight=1)
        
        # File Operations - Image 1
        file_frame = tk.LabelFrame(control_frame_left, text="📁 File Operations", bg="white")
        file_frame.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        tk.Button(file_frame, text="📂 Upload Image", command=self.upload_image, 
                 bg="#3498db", fg="white", font=("Arial", 9, "bold")).pack(side=tk.LEFT, padx=2, pady=5)
        tk.Button(file_frame, text="🔄 Reset", command=self.reset_image, 
                 bg="#e74c3c", fg="white", font=("Arial", 9, "bold")).pack(side=tk.LEFT, padx=2, pady=5)
        tk.Button(file_frame, text="💾 Export", command=self.export_image, 
                 bg="#27ae60", fg="white", font=("Arial", 9, "bold")).pack(side=tk.LEFT, padx=2, pady=5)
        
        # Color Operations
        color_frame = tk.LabelFrame(control_frame_left, text="🎨 Color Operations", bg="white")
        color_frame.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
        
        tk.Button(color_frame, text="🔄 Invert", command=self.invert_image, 
                 bg="#e67e22", fg="white", width=12).grid(row=0, column=0, padx=2, pady=2)
        tk.Button(color_frame, text="⚫ Grayscale", command=self.grayscale_image, 
                 bg="#95a5a6", fg="white", width=12).grid(row=0, column=1, padx=2, pady=2)
        
        # Brightness Control
        bright_frame = tk.LabelFrame(control_frame_left, text="💡 Brightness Control", bg="white")
        bright_frame.grid(row=2, column=0, sticky="ew", padx=5, pady=5)
        
        self.brightness_var = tk.DoubleVar(value=1.0)
        tk.Label(bright_frame, text="Level:", bg="white", font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        self.brightness_scale = Scale(
            bright_frame, from_=0.1, to=3.0, resolution=0.1, 
            orient=tk.HORIZONTAL, variable=self.brightness_var,
            command=self.adjust_brightness, bg="white"
        )
        self.brightness_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        tk.Label(bright_frame, textvariable=self.brightness_var, bg="white", 
                font=("Arial", 9, "bold"), width=4).pack(side=tk.LEFT, padx=5)
        
        # Geometric Operations
        geo_frame = tk.LabelFrame(control_frame_left, text="📐 Geometric Operations", bg="white")
        geo_frame.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
        
        # Rotation
        rot_subframe = tk.Frame(geo_frame, bg="white")
        rot_subframe.pack(fill=tk.X, padx=5, pady=2)
        tk.Label(rot_subframe, text="🔄 Rotate:", bg="white", font=("Arial", 9)).pack(side=tk.LEFT)
        tk.Button(rot_subframe, text="90°", command=lambda: self.rotate_image(90), 
                 bg="#3498db", fg="white", width=5).pack(side=tk.LEFT, padx=1)
        tk.Button(rot_subframe, text="180°", command=lambda: self.rotate_image(180), 
                 bg="#3498db", fg="white", width=5).pack(side=tk.LEFT, padx=1)
        tk.Button(rot_subframe, text="270°", command=lambda: self.rotate_image(270), 
                 bg="#3498db", fg="white", width=5).pack(side=tk.LEFT, padx=1)
        
        # Flipping
        flip_subframe = tk.Frame(geo_frame, bg="white")
        flip_subframe.pack(fill=tk.X, padx=5, pady=2)
        tk.Label(flip_subframe, text="↔️ Flip:", bg="white", font=("Arial", 9)).pack(side=tk.LEFT, padx=(0,5))
        tk.Button(flip_subframe, text="↔ Horizontal", command=lambda: self.flip_image('horizontal'), 
                 bg="#e67e22", fg="white", width=11).pack(side=tk.LEFT, padx=1)
        tk.Button(flip_subframe, text="↕ Vertical", command=lambda: self.flip_image('vertical'), 
                 bg="#e67e22", fg="white", width=11).pack(side=tk.LEFT, padx=1)
        
        # Zoom
        zoom_subframe = tk.Frame(geo_frame, bg="white")
        zoom_subframe.pack(fill=tk.X, padx=5, pady=2)
        tk.Label(zoom_subframe, text="🔍 Zoom:", bg="white", font=("Arial", 9)).pack(side=tk.LEFT)
        tk.Button(zoom_subframe, text="50%", command=lambda: self.zoom_image(0.5), 
                 bg="#16a085", fg="white", width=5).pack(side=tk.LEFT, padx=1)
        tk.Button(zoom_subframe, text="150%", command=lambda: self.zoom_image(1.5), 
                 bg="#16a085", fg="white", width=5).pack(side=tk.LEFT, padx=1)
        tk.Button(zoom_subframe, text="200%", command=lambda: self.zoom_image(2.0), 
                 bg="#16a085", fg="white", width=5).pack(side=tk.LEFT, padx=1)
        
        # Translation
        trans_subframe = tk.Frame(geo_frame, bg="white")
        trans_subframe.pack(fill=tk.X, padx=5, pady=2)
        tk.Label(trans_subframe, text="📍 Move X:", bg="white", font=("Arial", 9)).pack(side=tk.LEFT)
        self.trans_x = tk.Entry(trans_subframe, width=5)
        self.trans_x.insert(0, "0")
        self.trans_x.pack(side=tk.LEFT, padx=2)
        tk.Label(trans_subframe, text="Y:", bg="white", font=("Arial", 9)).pack(side=tk.LEFT)
        self.trans_y = tk.Entry(trans_subframe, width=5)
        self.trans_y.insert(0, "0")
        self.trans_y.pack(side=tk.LEFT, padx=2)
        tk.Button(trans_subframe, text="Apply", command=self.translate_image, 
                 bg="#9b59b6", fg="white", width=6).pack(side=tk.LEFT, padx=2)
        
        # === MIDDLE CONTROL PANEL - TWO IMAGES OPERATIONS ===
        middle_panel = tk.Frame(main_frame, bg="#ecf0f1")
        middle_panel.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=5)
        middle_panel.grid_rowconfigure(2, weight=1)
        
        control_frame_middle = tk.LabelFrame(
            middle_panel,
            text="🎭 Two Images Operations",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        control_frame_middle.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        control_frame_middle.grid_columnconfigure(0, weight=1)
        
        # File Operations - Image 2
        file_frame2 = tk.LabelFrame(control_frame_middle, text="📁 Second Image", bg="white")
        file_frame2.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        tk.Button(file_frame2, text="📂 Upload Image 2", command=self.upload_image2, 
                 bg="#9b59b6", fg="white", font=("Arial", 9, "bold")).pack(pady=5)
        
        self.image2_status = tk.Label(file_frame2, text="No second image loaded", 
                                     bg="white", fg="#7f8c8d", font=("Arial", 8))
        self.image2_status.pack(pady=2)
        
        # Arithmetic Operations
        arith_frame = tk.LabelFrame(control_frame_middle, text="➕ Arithmetic Operations", bg="white")
        arith_frame.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
        
        tk.Button(arith_frame, text="➕ Add", command=lambda: self.arithmetic_operation('add'), 
                 bg="#1abc9c", fg="white", width=12).grid(row=0, column=0, padx=2, pady=2)
        tk.Button(arith_frame, text="➖ Subtract", command=lambda: self.arithmetic_operation('subtract'), 
                 bg="#e74c3c", fg="white", width=12).grid(row=0, column=1, padx=2, pady=2)
        tk.Button(arith_frame, text="✖️ Multiply", command=lambda: self.arithmetic_operation('multiply'), 
                 bg="#9b59b6", fg="white", width=12).grid(row=1, column=0, padx=2, pady=2)
        tk.Button(arith_frame, text="➗ Divide", command=lambda: self.arithmetic_operation('divide'), 
                 bg="#f39c12", fg="white", width=12).grid(row=1, column=1, padx=2, pady=2)
        tk.Button(arith_frame, text="🎨 Blend 50/50", command=lambda: self.arithmetic_operation('blend'), 
                 bg="#16a085", fg="white", width=12).grid(row=2, column=0, columnspan=2, padx=2, pady=2)
        
        # Boolean Operations
        bool_frame = tk.LabelFrame(control_frame_middle, text="🔀 Boolean Operations", bg="white")
        bool_frame.grid(row=2, column=0, sticky="ew", padx=5, pady=5)
        
        tk.Button(bool_frame, text="AND", command=lambda: self.boolean_operation('and'), 
                 bg="#2980b9", fg="white", width=12).grid(row=0, column=0, padx=2, pady=2)
        tk.Button(bool_frame, text="OR", command=lambda: self.boolean_operation('or'), 
                 bg="#27ae60", fg="white", width=12).grid(row=0, column=1, padx=2, pady=2)
        tk.Button(bool_frame, text="XOR", command=lambda: self.boolean_operation('xor'), 
                 bg="#8e44ad", fg="white", width=12).grid(row=1, column=0, padx=2, pady=2)
        tk.Button(bool_frame, text="NOT (Image 1)", command=lambda: self.boolean_operation('not'), 
                 bg="#c0392b", fg="white", width=12).grid(row=1, column=1, padx=2, pady=2)
        
        # Info text
        info_text = tk.Label(
            control_frame_middle, 
            text="ℹ️ Operations will be applied\nbetween Image 1 and Image 2",
            bg="white", fg="#7f8c8d", font=("Arial", 8, "italic"),
            justify=tk.CENTER
        )
        info_text.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
        
        # === IMAGE PREVIEW (Left Panel) ===
        preview_frame = tk.LabelFrame(
            left_panel,
            text="🖼️ Image Preview",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        preview_frame.grid(row=2, column=0, sticky="nsew")
        preview_frame.grid_rowconfigure(0, weight=1)
        preview_frame.grid_columnconfigure(0, weight=1)
        
        # Image canvas
        self.image_canvas = tk.Canvas(preview_frame, bg="white", highlightthickness=0)
        v_scroll = tk.Scrollbar(preview_frame, orient=tk.VERTICAL, command=self.image_canvas.yview)
        h_scroll = tk.Scrollbar(preview_frame, orient=tk.HORIZONTAL, command=self.image_canvas.xview)
        
        self.image_canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        self.image_canvas.grid(row=0, column=0, sticky="nsew")
        v_scroll.grid(row=0, column=1, sticky="ns")
        h_scroll.grid(row=1, column=0, sticky="ew")
        
        # Bind hover event
        self.image_canvas.bind("<Motion>", self.on_mouse_hover)
        self.image_canvas.bind("<Leave>", self.on_mouse_leave)
        
        # Image info
        self.image_info_label = tk.Label(preview_frame, text="No image loaded", 
                                         font=("Arial", 9), bg="white", fg="#7f8c8d")
        self.image_info_label.grid(row=2, column=0, columnspan=2, pady=5)
        
        # === IMAGE 2 PREVIEW (Middle Panel) ===
        preview_frame2 = tk.LabelFrame(
            middle_panel,
            text="🖼️ Image 2 Preview",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        preview_frame2.grid(row=2, column=0, sticky="nsew")
        preview_frame2.grid_rowconfigure(0, weight=1)
        preview_frame2.grid_columnconfigure(0, weight=1)
        
        # Image 2 canvas
        self.image2_canvas = tk.Canvas(preview_frame2, bg="white", highlightthickness=0)
        v_scroll2 = tk.Scrollbar(preview_frame2, orient=tk.VERTICAL, command=self.image2_canvas.yview)
        
        self.image2_canvas.configure(yscrollcommand=v_scroll2.set)
        
        self.image2_canvas.grid(row=0, column=0, sticky="nsew")
        v_scroll2.grid(row=0, column=1, sticky="ns")
        
        # Image 2 info
        self.image2_info_label = tk.Label(preview_frame2, text="No second image", 
                                         font=("Arial", 8), bg="white", fg="#7f8c8d")
        self.image2_info_label.grid(row=1, column=0, columnspan=2, pady=5)
        
        # === RIGHT PANEL - Pixel Info & Matrix ===
        right_panel = tk.Frame(main_frame, bg="#ecf0f1")
        right_panel.grid(row=0, column=2, rowspan=2, sticky="nsew")
        right_panel.grid_rowconfigure(1, weight=1)
        
        # Pixel info frame
        info_frame = tk.LabelFrame(
            right_panel,
            text="🎯 Pixel Information (Hover on Image)",
            font=("Arial", 11, "bold"),
            bg="#34495e",
            fg="white"
        )
        info_frame.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        
        info_content = tk.Frame(info_frame, bg="#34495e")
        info_content.pack(fill=tk.X, padx=10, pady=10)
        
        self.pixel_coord_label = tk.Label(
            info_content, text="Coordinates: -", font=("Arial", 10, "bold"),
            bg="#34495e", fg="white"
        )
        self.pixel_coord_label.pack(side=tk.LEFT, padx=5)
        
        self.pixel_rgb_label = tk.Label(
            info_content, text="RGB: -", font=("Arial", 10, "bold"),
            bg="#34495e", fg="white"
        )
        self.pixel_rgb_label.pack(side=tk.LEFT, padx=5)
        
        self.color_preview_canvas = tk.Canvas(
            info_content, width=60, height=30, bg="white",
            highlightthickness=2, highlightbackground="#2c3e50"
        )
        self.color_preview_canvas.pack(side=tk.LEFT, padx=5)
        
        self.pixel_hex_label = tk.Label(
            info_content, text="HEX: -", font=("Arial", 10, "bold"),
            bg="#34495e", fg="white"
        )
        self.pixel_hex_label.pack(side=tk.LEFT, padx=5)
        
        # Matrix display
        matrix_frame = tk.LabelFrame(
            right_panel,
            text="📊 RGB Matrix",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        matrix_frame.grid(row=1, column=0, sticky="nsew")
        matrix_frame.grid_rowconfigure(0, weight=1)
        matrix_frame.grid_columnconfigure(0, weight=1)
        
        self.matrix_text = scrolledtext.ScrolledText(
            matrix_frame, wrap=tk.NONE, font=("Courier New", 8),
            bg="#f8f9fa", fg="#2c3e50"
        )
        self.matrix_text.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        
        h_scroll_matrix = tk.Scrollbar(matrix_frame, orient=tk.HORIZONTAL, 
                                       command=self.matrix_text.xview)
        h_scroll_matrix.grid(row=1, column=0, sticky="ew", padx=5)
        self.matrix_text.configure(xscrollcommand=h_scroll_matrix.set)
        
        # Status bar
        self.status_label = tk.Label(
            self.root, text="Status: Ready", font=("Arial", 9),
            bg="#34495e", fg="white", anchor="w", padx=10, pady=5
        )
        self.status_label.grid(row=2, column=0, sticky="ew")
    
    def upload_image(self):
        """Upload main image"""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                self.image_path = file_path
                self.original_image = Image.open(file_path)
                self.current_image = self.original_image.copy()
                
                self.display_image_preview()
                self.convert_to_matrix()
                
                self.status_label.config(text=f"Status: Image 1 loaded - {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image:\n{str(e)}")
    
    def upload_image2(self):
        """Upload second image for operations"""
        file_path = filedialog.askopenfilename(
            title="Select Second Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                self.image2_path = file_path
                self.original_image2 = Image.open(file_path)
                
                # Resize image2 to match image1
                if self.original_image:
                    self.original_image2 = self.original_image2.resize(self.original_image.size)
                
                # Display image 2 preview
                self.display_image2_preview()
                
                self.image2_status.config(text=f"✓ {os.path.basename(file_path)}", fg="#27ae60")
                self.status_label.config(text=f"Status: Image 2 loaded - {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load second image:\n{str(e)}")
    
    def display_image2_preview(self):
        """Display second image in canvas"""
        if self.original_image2:
            display_img = self.original_image2.copy()
            max_width, max_height = 400, 500
            
            width, height = display_img.size
            self.scale_factor2 = min(max_width/width, max_height/height, 1)
            new_width = int(width * self.scale_factor2)
            new_height = int(height * self.scale_factor2)
            
            if self.scale_factor2 < 1:
                display_img = display_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            self.display_image2 = ImageTk.PhotoImage(display_img)
            
            self.image2_canvas.delete("all")
            self.image2_canvas.create_image(0, 0, anchor=tk.NW, image=self.display_image2, tags="image2")
            self.image2_canvas.config(scrollregion=self.image2_canvas.bbox("all"))
            
            self.image2_info_label.config(
                text=f"Size: {width}x{height} | Mode: {self.original_image2.mode}"
            )
    
    def display_image_preview(self):
        """Display image in canvas"""
        if self.current_image:
            display_img = self.current_image.copy()
            max_width, max_height = 500, 600
            
            width, height = display_img.size
            self.scale_factor = min(max_width/width, max_height/height, 1)
            new_width = int(width * self.scale_factor)
            new_height = int(height * self.scale_factor)
            
            if self.scale_factor < 1:
                display_img = display_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            self.display_image = ImageTk.PhotoImage(display_img)
            
            self.image_canvas.delete("all")
            self.image_canvas.create_image(0, 0, anchor=tk.NW, image=self.display_image, tags="image")
            self.image_canvas.config(scrollregion=self.image_canvas.bbox("all"))
            
            self.image_info_label.config(
                text=f"Size: {width}x{height} | Mode: {self.current_image.mode}"
            )
    
    def convert_to_matrix(self):
        """Convert image to RGB matrix"""
        if self.current_image:
            try:
                img_rgb = self.current_image.convert('RGB')
                self.rgb_matrix = np.array(img_rgb)
                self.display_matrix()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to convert to matrix:\n{str(e)}")
    
    def display_matrix(self):
        """Display RGB matrix"""
        if self.rgb_matrix is not None:
            self.matrix_text.delete(1.0, tk.END)
            
            height, width, channels = self.rgb_matrix.shape
            
            header = f"{'='*60}\n"
            header += f"RGB MATRIX - Dimensions: {height}x{width}x{channels}\n"
            header += f"Height/Y (Rows): {height} pixels | Width/X (Columns): {width} pixels\n"
            header += f"{'='*60}\n\n"
            self.matrix_text.insert(tk.END, header)
            
            # Limit display for large images
            display_height = min(30, height)
            display_width = min(30, width)
            
            if height > 30 or width > 30:
                self.matrix_text.insert(tk.END, f"Showing {display_height}x{display_width} sample (from {height}x{width}):\n\n")
            
            # Column headers
            header_text = "         "
            for x in range(display_width):
                header_text += f"  X={x:2d}      "
            self.matrix_text.insert(tk.END, header_text + "\n")
            
            separator = "         " + "─" * (display_width * 13) + "\n"
            self.matrix_text.insert(tk.END, separator)
            
            # Matrix data
            for y in range(display_height):
                row_text = f"Y={y:2d} | "
                for x in range(display_width):
                    r, g, b = self.rgb_matrix[y, x]
                    row_text += f"[{r:3d},{g:3d},{b:3d}] "
                self.matrix_text.insert(tk.END, row_text + "\n")
    
    def on_mouse_hover(self, event):
        """Handle mouse hover"""
        if self.rgb_matrix is None or self.current_image is None:
            return
        
        canvas_x = self.image_canvas.canvasx(event.x)
        canvas_y = self.image_canvas.canvasy(event.y)
        
        img_x = int(canvas_x / self.scale_factor)
        img_y = int(canvas_y / self.scale_factor)
        
        height, width, _ = self.rgb_matrix.shape
        
        if 0 <= img_x < width and 0 <= img_y < height:
            r, g, b = self.rgb_matrix[img_y, img_x]
            
            self.pixel_coord_label.config(text=f"Coordinates: X={img_x}, Y={img_y}")
            self.pixel_rgb_label.config(text=f"RGB: [{r}, {g}, {b}]")
            
            hex_color = f"#{r:02x}{g:02x}{b:02x}"
            self.pixel_hex_label.config(text=f"HEX: {hex_color.upper()}")
            
            self.color_preview_canvas.delete("all")
            self.color_preview_canvas.create_rectangle(0, 0, 60, 30, fill=hex_color, outline="")
        else:
            self.on_mouse_leave(None)
    
    def on_mouse_leave(self, event):
        """Reset pixel info"""
        self.pixel_coord_label.config(text="Coordinates: -")
        self.pixel_rgb_label.config(text="RGB: -")
        self.pixel_hex_label.config(text="HEX: -")
        self.color_preview_canvas.delete("all")
        self.color_preview_canvas.create_rectangle(0, 0, 60, 30, fill="white", outline="")
    
    # === IMAGE PROCESSING OPERATIONS ===
    
    def invert_image(self):
        """Invert image colors"""
        if self.current_image:
            try:
                img_array = np.array(self.current_image)
                inverted = 255 - img_array
                self.current_image = Image.fromarray(inverted.astype('uint8'))
                self.update_display()
                self.status_label.config(text="Status: Image inverted")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to invert image:\n{str(e)}")
    
    def grayscale_image(self):
        """Convert to grayscale"""
        if self.current_image:
            try:
                self.current_image = self.current_image.convert('L').convert('RGB')
                self.update_display()
                self.status_label.config(text="Status: Converted to grayscale")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to convert to grayscale:\n{str(e)}")
    
    def adjust_brightness(self, value=None):
        """Adjust brightness"""
        if self.original_image:
            try:
                brightness_value = self.brightness_var.get()
                enhancer = ImageEnhance.Brightness(self.original_image)
                self.current_image = enhancer.enhance(brightness_value)
                self.update_display()
                self.status_label.config(text=f"Status: Brightness adjusted to {brightness_value:.1f}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to adjust brightness:\n{str(e)}")
    
    def reset_image(self):
        """Reset to original image"""
        if self.original_image:
            self.current_image = self.original_image.copy()
            self.brightness_var.set(1.0)
            self.update_display()
            self.status_label.config(text="Status: Image reset to original")
    
    def arithmetic_operation(self, operation):
        """Perform arithmetic operations on two images"""
        if not self.original_image:
            messagebox.showwarning("Warning", "Please load Image 1 first!")
            return
        
        if not self.original_image2:
            messagebox.showwarning("Warning", "Please load Image 2 for arithmetic operations!")
            return
        
        try:
            img1_array = np.array(self.current_image, dtype=np.float32)
            img2_array = np.array(self.original_image2, dtype=np.float32)
            
            if operation == 'add':
                result = np.clip(img1_array + img2_array, 0, 255)
            elif operation == 'subtract':
                result = np.clip(img1_array - img2_array, 0, 255)
            elif operation == 'multiply':
                result = np.clip((img1_array * img2_array) / 255, 0, 255)
            elif operation == 'divide':
                result = np.clip((img1_array / (img2_array + 1)) * 255, 0, 255)
            elif operation == 'blend':
                result = np.clip((img1_array * 0.5 + img2_array * 0.5), 0, 255)
            
            self.current_image = Image.fromarray(result.astype('uint8'))
            self.update_display()
            self.status_label.config(text=f"Status: {operation.capitalize()} operation applied")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to perform {operation}:\n{str(e)}")
    
    def boolean_operation(self, operation):
        """Perform boolean operations"""
        if operation == 'not':
            # NOT operation only needs one image
            if self.current_image:
                try:
                    img_array = np.array(self.current_image)
                    result = np.bitwise_not(img_array)
                    self.current_image = Image.fromarray(result.astype('uint8'))
                    self.update_display()
                    self.status_label.config(text=f"Status: Boolean NOT applied")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to perform NOT:\n{str(e)}")
            return
        
        # Other boolean operations need two images
        if not self.original_image or not self.original_image2:
            messagebox.showwarning("Warning", "Please load both images for boolean operations!")
            return
        
        try:
            img1_array = np.array(self.current_image)
            img2_array = np.array(self.original_image2)
            
            if operation == 'and':
                result = np.bitwise_and(img1_array, img2_array)
            elif operation == 'or':
                result = np.bitwise_or(img1_array, img2_array)
            elif operation == 'xor':
                result = np.bitwise_xor(img1_array, img2_array)
            
            self.current_image = Image.fromarray(result.astype('uint8'))
            self.update_display()
            self.status_label.config(text=f"Status: Boolean {operation.upper()} applied")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to perform {operation}:\n{str(e)}")
    
    def rotate_image(self, angle):
        """Rotate image"""
        if self.current_image:
            try:
                self.current_image = self.current_image.rotate(angle, expand=True)
                self.update_display()
                self.status_label.config(text=f"Status: Rotated {angle}°")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to rotate image:\n{str(e)}")
    
    def flip_image(self, direction):
        """Flip image"""
        if self.current_image:
            try:
                if direction == 'horizontal':
                    self.current_image = self.current_image.transpose(Image.FLIP_LEFT_RIGHT)
                else:
                    self.current_image = self.current_image.transpose(Image.FLIP_TOP_BOTTOM)
                self.update_display()
                self.status_label.config(text=f"Status: Flipped {direction}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to flip image:\n{str(e)}")
    
    def zoom_image(self, factor):
        """Zoom image"""
        if self.current_image:
            try:
                width, height = self.current_image.size
                new_size = (int(width * factor), int(height * factor))
                self.current_image = self.current_image.resize(new_size, Image.Resampling.LANCZOS)
                self.update_display()
                self.status_label.config(text=f"Status: Zoomed to {int(factor*100)}%")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to zoom image:\n{str(e)}")
    
    def translate_image(self):
        """Translate image"""
        if self.current_image:
            try:
                tx = int(self.trans_x.get())
                ty = int(self.trans_y.get())
                
                img_array = np.array(self.current_image)
                height, width = img_array.shape[:2]
                
                # Create transformation matrix
                M = np.float32([[1, 0, tx], [0, 1, ty]])
                
                # Apply translation using numpy
                result = np.zeros_like(img_array)
                
                for y in range(height):
                    for x in range(width):
                        new_x = x + tx
                        new_y = y + ty
                        if 0 <= new_x < width and 0 <= new_y < height:
                            result[new_y, new_x] = img_array[y, x]
                
                self.current_image = Image.fromarray(result.astype('uint8'))
                self.update_display()
                self.status_label.config(text=f"Status: Translated by ({tx}, {ty})")
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers for translation!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to translate image:\n{str(e)}")
    
    def update_display(self):
        """Update image preview and matrix"""
        self.display_image_preview()
        self.convert_to_matrix()
    
    def export_image(self):
        """Export processed image"""
        if self.current_image:
            file_path = filedialog.asksaveasfilename(
                title="Save Image",
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
            )
            
            if file_path:
                try:
                    self.current_image.save(file_path)
                    messagebox.showinfo("Success", f"Image saved to:\n{file_path}")
                    self.status_label.config(text=f"Status: Image exported to {os.path.basename(file_path)}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to export image:\n{str(e)}")

def main():
    root = tk.Tk()
    app = ImageProcessingApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
