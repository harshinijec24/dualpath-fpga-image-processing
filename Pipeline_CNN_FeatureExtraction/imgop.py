import numpy as np
import cv2

# Load FPGA output
data = np.loadtxt("output.txt")
fpga = data.reshape(14,14)

fpga = cv2.normalize(fpga, None, 0, 255, cv2.NORM_MINMAX)
fpga = fpga.astype('uint8')

# Resize FPGA output to 16x16
fpga = cv2.resize(fpga, (16,16), interpolation=cv2.INTER_NEAREST)

# Load original
orig = cv2.imread("test.png", 0)
orig = cv2.resize(orig, (16,16))

# Combine (NOW WORKS ✅)
enhanced = cv2.addWeighted(orig, 0.7, fpga, 0.3, 0)

# Upscale for viewing
orig_big = cv2.resize(orig, (256,256), interpolation=cv2.INTER_NEAREST)
fpga_big = cv2.resize(fpga, (256,256), interpolation=cv2.INTER_NEAREST)
enh_big = cv2.resize(enhanced, (256,256), interpolation=cv2.INTER_NEAREST)

# Save
cv2.imwrite("orig.png", orig_big)
cv2.imwrite("feature.png", fpga_big)
cv2.imwrite("enhanced.png", enh_big)

print("Images generated successfully!")