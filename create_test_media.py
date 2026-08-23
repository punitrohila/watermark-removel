import cv2
import numpy as np

# Create an image
img = np.ones((480, 640, 3), dtype=np.uint8) * 200
cv2.putText(img, "TEST IMAGE", (200, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
# Add a "gemini" style watermark
cv2.putText(img, "✨ AI Generated", (15, 460), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 2)
cv2.imwrite("test_image.png", img)
print("Created test_image.png")

# Create a short video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('test_video.mp4', fourcc, 30.0, (640, 480))

for i in range(30):
    frame = np.ones((480, 640, 3), dtype=np.uint8) * 200
    cv2.putText(frame, f"FRAME {i}", (250, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    # Add a "gemini" style watermark
    cv2.putText(frame, "✨ AI Generated", (15, 460), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 2)
    out.write(frame)
out.release()
print("Created test_video.mp4")

