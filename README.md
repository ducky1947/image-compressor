# Image Compressor

A Python-based image compression application with a user-friendly GUI that allows you to upload images and compress them with adjustable quality settings.

## Features

- **Easy-to-use GUI**: Simple and intuitive interface built with Tkinter
- **Multiple Format Support**: Supports JPEG, PNG, BMP, TIFF, and GIF files
- **Adjustable Quality**: Compression quality slider (10-100%)
- **Real-time Statistics**: Shows file sizes and compression ratio
- **Side-by-side Comparison**: View original and compressed images simultaneously
- **Save Functionality**: Save compressed images to your desired location

## Installation

1. **Clone or download this repository**
2. **Create a Python virtual environment** (recommended):
   ```bash
   python -m venv dlenenv
   ```
3. **Activate the virtual environment**:
   - Windows: `dlenenv\Scripts\activate`
   - macOS/Linux: `source dlenenv/bin/activate`
4. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application**:
   ```bash
   python image_compressor.py
   ```

2. **Using the Image Compressor**:
   - Click "Upload Image" to select an image file
   - Adjust the compression quality using the slider (lower values = higher compression)
   - Click "Compress Image" to process the image
   - View the results in the side-by-side comparison
   - Click "Save Compressed" to save the compressed image

## How It Works

The application uses the PIL (Python Imaging Library) to:
- Load and display images
- Convert images to RGB format when necessary
- Apply JPEG compression with the specified quality level
- Calculate compression statistics

## Supported Formats

### Input Formats:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- TIFF (.tiff)
- GIF (.gif)

### Output Formats:
- JPEG (.jpg) - Default for compression
- PNG (.png) - Available for saving

## Requirements

- Python 3.7+
- Pillow (PIL)
- Tkinter (usually included with Python)
- NumPy
- OpenCV (for advanced image processing capabilities)

## Project Structure

```
image-compressor/
├── image_compressor.py    # Main application file
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## Screenshots

The application provides:
- A clean, modern interface
- Real-time compression statistics
- Progress indication during processing
- Error handling for unsupported files

## Tips for Best Results

1. **For photos**: Use quality settings between 70-95
2. **For graphics/logos**: Consider PNG format for better quality
3. **For maximum compression**: Use quality settings below 70
4. **For minimal quality loss**: Use quality settings above 85

## Troubleshooting

### Common Issues:
- **"No module named PIL"**: Install Pillow using `pip install Pillow`
- **Image won't load**: Ensure the file format is supported
- **Application freezes**: Large images may take time to process

### Performance Tips:
- Larger images take more time to process
- The application shows a progress bar during compression
- Very high-resolution images may need more processing time

## License

This project is open-source and available under the MIT License.

## Contributing

Feel free to contribute to this project by:
1. Reporting bugs
2. Suggesting new features
3. Submitting pull requests

## Future Enhancements

Potential improvements for future versions:
- Batch processing multiple images
- Additional compression algorithms
- More output format options
- Advanced compression settings
- Image resizing options
