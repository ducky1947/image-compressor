import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import os
import threading

class ImageCompressor:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Compressor")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Make window more visible
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after_idle(lambda: self.root.attributes('-topmost', False))
        
        # Variables
        self.original_image = None
        self.compressed_image = None
        self.original_path = ""
        self.original_size = 0
        self.compressed_size = 0
        
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="Image Compressor", 
                              font=('Arial', 24, 'bold'), 
                              bg='#f0f0f0', fg='#333333')
        title_label.pack(pady=20)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Left frame for original image
        left_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        left_frame.pack(side='left', expand=True, fill='both', padx=(0, 10))
        
        tk.Label(left_frame, text="Original Image", 
                font=('Arial', 14, 'bold'), bg='white').pack(pady=10)
        
        self.original_canvas = tk.Canvas(left_frame, width=300, height=300, 
                                       bg='#f8f8f8', relief='sunken', bd=1)
        self.original_canvas.pack(pady=10)
        
        self.original_info_label = tk.Label(left_frame, text="No image selected", 
                                          font=('Arial', 10), bg='white')
        self.original_info_label.pack(pady=5)
        
        # Right frame for compressed image
        right_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_frame.pack(side='right', expand=True, fill='both', padx=(10, 0))
        
        tk.Label(right_frame, text="Compressed Image", 
                font=('Arial', 14, 'bold'), bg='white').pack(pady=10)
        
        self.compressed_canvas = tk.Canvas(right_frame, width=300, height=300, 
                                         bg='#f8f8f8', relief='sunken', bd=1)
        self.compressed_canvas.pack(pady=10)
        
        self.compressed_info_label = tk.Label(right_frame, text="No compression yet", 
                                            font=('Arial', 10), bg='white')
        self.compressed_info_label.pack(pady=5)
        
        # Control frame
        control_frame = tk.Frame(self.root, bg='#f0f0f0')
        control_frame.pack(pady=20)
        
        # Upload button
        upload_btn = tk.Button(control_frame, text="Upload Image", 
                              command=self.upload_image, 
                              font=('Arial', 12, 'bold'),
                              bg='#4CAF50', fg='white', 
                              padx=20, pady=10,
                              cursor='hand2')
        upload_btn.pack(side='left', padx=10)
        
        # Quality frame
        quality_frame = tk.Frame(control_frame, bg='#f0f0f0')
        quality_frame.pack(side='left', padx=20)
        
        tk.Label(quality_frame, text="Compression Quality:", 
                font=('Arial', 10), bg='#f0f0f0').pack()
        
        self.quality_var = tk.IntVar(value=85)
        self.quality_scale = tk.Scale(quality_frame, from_=10, to=100, 
                                    orient='horizontal', variable=self.quality_var,
                                    bg='#f0f0f0', length=200)
        self.quality_scale.pack()
        
        # Compress button
        compress_btn = tk.Button(control_frame, text="Compress Image", 
                               command=self.compress_image, 
                               font=('Arial', 12, 'bold'),
                               bg='#2196F3', fg='white', 
                               padx=20, pady=10,
                               cursor='hand2')
        compress_btn.pack(side='left', padx=10)
        
        # Save button
        save_btn = tk.Button(control_frame, text="Save Compressed", 
                           command=self.save_compressed, 
                           font=('Arial', 12, 'bold'),
                           bg='#FF9800', fg='white', 
                           padx=20, pady=10,
                           cursor='hand2')
        save_btn.pack(side='left', padx=10)
        
        # Progress bar
        self.progress = ttk.Progressbar(self.root, mode='indeterminate')
        self.progress.pack(pady=10, padx=20, fill='x')
        
        # Statistics frame
        stats_frame = tk.Frame(self.root, bg='#e8e8e8', relief='raised', bd=1)
        stats_frame.pack(fill='x', padx=20, pady=10)
        
        self.stats_label = tk.Label(stats_frame, 
                                   text="Select an image to see compression statistics", 
                                   font=('Arial', 12), bg='#e8e8e8', fg='#333333')
        self.stats_label.pack(pady=10)
    
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.gif"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.original_path = file_path
                self.original_image = Image.open(file_path)
                self.original_size = os.path.getsize(file_path)
                
                # Display original image
                self.display_image(self.original_image, self.original_canvas)
                
                # Update info
                width, height = self.original_image.size
                size_kb = self.original_size / 1024
                self.original_info_label.config(
                    text=f"Size: {width}x{height}\nFile size: {size_kb:.1f} KB"
                )
                
                # Clear compressed image
                self.compressed_canvas.delete("all")
                self.compressed_info_label.config(text="Ready for compression")
                self.compressed_image = None
                
                self.update_statistics()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {str(e)}")
    
    def display_image(self, image, canvas):
        # Resize image to fit canvas while maintaining aspect ratio
        canvas_width = canvas.winfo_width() or 300
        canvas_height = canvas.winfo_height() or 300
        
        if canvas_width <= 1:
            canvas_width = 300
        if canvas_height <= 1:
            canvas_height = 300
        
        image_copy = image.copy()
        image_copy.thumbnail((canvas_width - 20, canvas_height - 20), Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(image_copy)
        
        # Clear canvas and display image
        canvas.delete("all")
        canvas.create_image(canvas_width // 2, canvas_height // 2, 
                          image=photo, anchor='center')
        
        # Keep a reference to prevent garbage collection
        canvas.image = photo
    
    def compress_image(self):
        if not self.original_image:
            messagebox.showwarning("Warning", "Please upload an image first!")
            return
        
        # Start progress bar
        self.progress.start(10)
        
        # Run compression in a separate thread to prevent UI freezing
        thread = threading.Thread(target=self._compress_worker)
        thread.daemon = True
        thread.start()
    
    def _compress_worker(self):
        try:
            # Create compressed image
            quality = self.quality_var.get()
            
            # Convert image if needed
            if self.original_image.mode in ('RGBA', 'P'):
                # Convert to RGB for JPEG compression
                rgb_image = Image.new('RGB', self.original_image.size, (255, 255, 255))
                if self.original_image.mode == 'P':
                    self.original_image = self.original_image.convert('RGBA')
                rgb_image.paste(self.original_image, mask=self.original_image.split()[-1] if self.original_image.mode == 'RGBA' else None)
                self.compressed_image = rgb_image
            else:
                self.compressed_image = self.original_image.copy()
            
            # Save to temporary location to get compressed size
            temp_path = "temp_compressed.jpg"
            self.compressed_image.save(temp_path, "JPEG", quality=quality, optimize=True)
            
            # Reload compressed image and get size
            self.compressed_image = Image.open(temp_path)
            self.compressed_size = os.path.getsize(temp_path)
            
            # Update UI in main thread
            self.root.after(0, self._update_compressed_ui)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Compression failed: {str(e)}"))
        finally:
            self.root.after(0, self.progress.stop)
    
    def _update_compressed_ui(self):
        # Display compressed image
        self.display_image(self.compressed_image, self.compressed_canvas)
        
        # Update info
        width, height = self.compressed_image.size
        size_kb = self.compressed_size / 1024
        self.compressed_info_label.config(
            text=f"Size: {width}x{height}\nFile size: {size_kb:.1f} KB"
        )
        
        self.update_statistics()
    
    def save_compressed(self):
        if not self.compressed_image:
            messagebox.showwarning("Warning", "No compressed image to save!")
            return
        
        # Get save location
        file_path = filedialog.asksaveasfilename(
            title="Save compressed image",
            defaultextension=".jpg",
            filetypes=[
                ("JPEG files", "*.jpg"),
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                quality = self.quality_var.get()
                if file_path.lower().endswith('.png'):
                    self.compressed_image.save(file_path, "PNG", optimize=True)
                else:
                    self.compressed_image.save(file_path, "JPEG", quality=quality, optimize=True)
                messagebox.showinfo("Success", "Compressed image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image: {str(e)}")
    
    def update_statistics(self):
        if self.original_size and self.compressed_size:
            original_kb = self.original_size / 1024
            compressed_kb = self.compressed_size / 1024
            compression_ratio = (1 - self.compressed_size / self.original_size) * 100
            
            stats_text = (f"Original: {original_kb:.1f} KB | "
                         f"Compressed: {compressed_kb:.1f} KB | "
                         f"Compression: {compression_ratio:.1f}% reduction")
        elif self.original_size:
            original_kb = self.original_size / 1024
            stats_text = f"Original: {original_kb:.1f} KB | Ready for compression"
        else:
            stats_text = "Select an image to see compression statistics"
        
        self.stats_label.config(text=stats_text)

def main():
    try:
        print("Starting Image Compressor application...")
        print("Initializing tkinter...")
        root = tk.Tk()
        print("Creating ImageCompressor instance...")
        app = ImageCompressor(root)
        print("Starting main loop...")
        root.mainloop()
        print("Application closed.")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
