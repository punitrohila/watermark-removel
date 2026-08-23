import cv2
import numpy as np
import argparse
import os

def create_mask(image_shape, bbox=None, gemini=False):
    """
    Create a binary mask for inpainting.
    image_shape: (height, width, channels)
    bbox: (x, y, w, h)
    gemini: boolean, if True, creates a mask at the bottom left corner typically used for Gemini watermarks
    """
    height, width = image_shape[:2]
    mask = np.zeros((height, width), dtype=np.uint8)
    
    if gemini:
        # Assuming Gemini watermark is in the bottom left, typically small text/logo
        w, h = min(250, width//3), min(60, height//10)
        x = 10
        y = max(0, height - h - 10)
        cv2.rectangle(mask, (x, y), (x + w, y + h), 255, -1)
    elif bbox:
        x, y, w, h = bbox
        cv2.rectangle(mask, (x, y), (x + w, y + h), 255, -1)
    return mask

def process_image(input_path, output_path, mask_path=None, bbox=None, gemini=False):
    img = cv2.imread(input_path)
    if img is None:
        raise ValueError(f"Could not read image: {input_path}")
        
    if mask_path:
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
        if mask is None:
            raise ValueError(f"Could not read mask: {mask_path}")
        # Ensure mask is same size
        mask = cv2.resize(mask, (img.shape[1], img.shape[0]))
    else:
        mask = create_mask(img.shape, bbox, gemini)
        
    result = cv2.inpaint(img, mask, 3, cv2.INPAINT_TELEA)
    cv2.imwrite(output_path, result)
    print(f"Processed image saved to {output_path}")

def process_video(input_path, output_path, mask_path=None, bbox=None, gemini=False):
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        raise ValueError(f"Could not open video: {input_path}")
        
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    if mask_path:
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
        if mask is None:
            raise ValueError(f"Could not read mask: {mask_path}")
        mask = cv2.resize(mask, (width, height))
    else:
        mask = create_mask((height, width, 3), bbox, gemini)
        
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"Processing {frame_count} frames...")
    
    count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        result = cv2.inpaint(frame, mask, 3, cv2.INPAINT_TELEA)
        out.write(result)
        
        count += 1
        if count % 10 == 0:
            print(f"Processed {count}/{frame_count} frames", end='\r')
            
    print(f"\nProcessed video saved to {output_path}")
    cap.release()
    out.release()

def main():
    parser = argparse.ArgumentParser(description="Remove watermarks from images and videos using OpenCV inpainting.")
    parser.add_argument("-i", "--input", required=True, help="Path to input image or video")
    parser.add_argument("-o", "--output", required=True, help="Path to output image or video")
    parser.add_argument("-m", "--mask", help="Path to custom binary mask image (white pixels indicate watermark)")
    parser.add_argument("-b", "--bbox", type=int, nargs=4, metavar=('X', 'Y', 'W', 'H'), 
                        help="Bounding box of the watermark: x y width height")
    parser.add_argument("--gemini", action="store_true", help="Use preset bounding box for common corner watermarks (e.g., Gemini)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' does not exist.")
        return
        
    ext = os.path.splitext(args.input)[1].lower()
    image_exts = ['.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.webp']
    video_exts = ['.mp4', '.avi', '.mov', '.mkv', '.webm']
    
    try:
        if ext in image_exts:
            process_image(args.input, args.output, args.mask, args.bbox, args.gemini)
        elif ext in video_exts:
            process_video(args.input, args.output, args.mask, args.bbox, args.gemini)
        else:
            print(f"Error: Unsupported file extension '{ext}'")
    except Exception as e:
        print(f"Error processing file: {e}")

if __name__ == "__main__":
    main()
