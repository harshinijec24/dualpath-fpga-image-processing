import cv2
import os

folder = "project_images"  

files = os.listdir(folder)
if len(files) == 0:
    print("No images found!")
    exit()

img_path = os.path.join(folder, files[0])
img = cv2.imread(img_path, 0)

if img is None:
    print("Error loading image:", img_path)
    exit()

h, w = img.shape
print("Image size:", h, "x", w)
print("SIZE:", h * w)

flat = img.flatten()

with open("image.mem", "w") as f:
    for val in flat:
        f.write(f"{val:02x}\n")   

print("MEM file created")