import cv2

img = cv2.imread("test.png", cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img, (16,16))

with open("image.mem", "w") as f:
    for row in img:
        for val in row:
            f.write(f"{val:02x}\n")

print("image.mem created")