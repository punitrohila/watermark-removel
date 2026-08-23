# Watermark Remover

A Python tool to remove watermarks from images and videos using OpenCV's inpainting techniques.

## Prerequisites

Make sure you have installed the required dependencies:
```bash
pip install opencv-python numpy
```

## Usage

```bash
python watermark_remover.py -i <input_file> -o <output_file> [options]
```

### Removing a Gemini-style corner watermark

If you want to remove a watermark typically placed at the bottom left corner (like the one added by Google Gemini):
```bash
python watermark_remover.py -i my_image.png -o cleaned_image.png --gemini
```
This works for videos as well:
```bash
python watermark_remover.py -i my_video.mp4 -o cleaned_video.mp4 --gemini
```

### Specifying a Bounding Box

If you know the exact coordinates of the watermark:
```bash
# -b X Y Width Height
python watermark_remover.py -i input.jpg -o output.jpg -b 10 10 200 50
```

### Using a Custom Mask Image

You can also use a custom black-and-white mask image, where white pixels indicate the area of the watermark you want to remove.
```bash
python watermark_remover.py -i input.mp4 -o output.mp4 -m mask.png
```

## Supported Formats

- Images: `.png`, `.jpg`, `.jpeg`, `.bmp`, `.tiff`, `.webp`
- Videos: `.mp4`, `.avi`, `.mov`, `.mkv`, `.webm`
