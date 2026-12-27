import cv2
import numpy as np

def average_color_hsv(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    avg_h = np.mean(hsv[:, :, 0])
    avg_s = np.mean(hsv[:, :, 1])
    avg_v = np.mean(hsv[:, :, 2])
    return avg_h, avg_s, avg_v

def classify(avg_h, avg_s, avg_v):
    if 85 <= avg_h <= 110 and 30 <= avg_s <= 90 and 115 <= avg_v <= 150:
        return "The leaf is healthy"
    elif 20 <= avg_h <= 90 and 101 <= avg_s <= 163 and 144.5 <= avg_v <= 171.5:
        return "The leaf is wilted"
    elif 30 <= avg_h <= 42 and 110 <= avg_s <= 175 and 120 <= avg_v <= 175:
        return "The leaf is infected whis a disease"
    elif 42 <= avg_h <= 100 and 60 <= avg_s <= 110 and 98 <= avg_v <= 150:
     return "The leaf is dead"
    else:
     return "Unknown"

print("Please inter image number from 1 to 20:")
num = input("Image number: ")

img_path = f"dataset/{num}.jpg"

img = cv2.imread(img_path)
if img is None:
    print(" Image not found! Check the number or folder name.")
    exit()

avg_h, avg_s, avg_v = average_color_hsv(img)
result = classify(avg_h, avg_s, avg_v)

print(f"Image Selected: {img_path}")
print(f"Average H: {avg_h:.2f}")
print(f"Average S: {avg_s:.2f}")
print(f"Average V: {avg_v:.2f}")
print(f"Classification: {result}")

cv2.imshow(f"Image {num} - Classified as {result}", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
