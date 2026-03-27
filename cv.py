import cv2
import matplotlib.pyplot as plt

# Load image (replace with your image path)
image_path = "image_path\\9694139-interceptor-650-and-continental-gt.jpg"
img = cv2.imread(image_path) # Reads image → converts to numbers

# Check if image is loaded
if img is None:
    print("Error: Image not found!")
else:
    # Convert BGR (OpenCV format) to RGB (Matplotlib format)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Display using matplotlib
    plt.imshow(img_rgb)
    plt.title("Loaded Image")
    plt.axis('off')  # Hide axis
    plt.show() # Converts numbers → shows image