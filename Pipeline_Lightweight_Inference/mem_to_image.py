import numpy as np
import cv2


H = 941
W = 1612

with open("output.mem", "r") as f:
    data = [int(line.strip()) for line in f if line.strip()]

data = np.array(data)

img = data.reshape(H, W).astype(np.uint8)

cv2.imwrite("fpga_output.png", img)

print("✅ Exact image restored")