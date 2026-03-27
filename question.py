import cv2

# =========================
# 1. LOAD IMAGE
# =========================
image_path = r"C:\Users\croma\Downloads\9694139-interceptor-650-and-continental-gt.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError("Image not found. Check path!")

# =========================
# 2. RESIZE & CROP
# =========================
resized = cv2.resize(image, (800, 600))
cropped = resized[100:400, 100:400]

# =========================
# 3. BLURRING
# =========================
avg_blur = cv2.blur(resized, (5, 5))
gaussian_blur = cv2.GaussianBlur(resized, (5, 5), 0)
median_blur = cv2.medianBlur(resized, 5)

# =========================
# 4. THRESHOLDING
# =========================
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

adaptive = cv2.adaptiveThreshold(
    gray, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    11, 2
)

# =========================
# 5. EDGE DETECTION
# =========================
edges = cv2.Canny(resized, 100, 200)

# =========================
# 6. DRAWING
# =========================
draw_img = resized.copy()

cv2.line(draw_img, (50, 50), (300, 50), (255, 0, 0), 3)
cv2.rectangle(draw_img, (50, 100), (300, 200), (0, 255, 0), 2)
cv2.circle(draw_img, (200, 300), 50, (0, 0, 255), -1)

cv2.putText(draw_img, "Computer Vision", (50, 500),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

# =========================
# 7. DISPLAY OUTPUTS
# =========================
cv2.imshow("Original", image)
cv2.imshow("Resized", resized)
cv2.imshow("Cropped", cropped)

cv2.imshow("Average Blur", avg_blur)
cv2.imshow("Gaussian Blur", gaussian_blur)
cv2.imshow("Median Blur", median_blur)

cv2.imshow("Binary Threshold", binary)
cv2.imshow("Adaptive Threshold", adaptive)

cv2.imshow("Edges", edges)
cv2.imshow("Drawing", draw_img)

cv2.waitKey(0)
cv2.destroyAllWindows()

# In OpenCV, color images are stored as 3D arrays in BGR order (Blue, Green, Red), not RGB. 
# Each pixel has three channel values (usually 0–255 for uint8) representing blue, green, and red intensities. 
# When working with libraries that expect RGB (like Matplotlib), you typically convert using cv2.cvtColor(img, cv2.COLOR_BGR2RGB). 
# OpenCV also supports many other color spaces like HSV and LAB, and you convert between them with cv2.cvtColor