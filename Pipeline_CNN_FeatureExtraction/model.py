import cv2
import os
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras import layers, models

# =========================
# CONFIG
# =========================
IMG_SIZE = 128
DATASET_PATH = "C:/Users/jveda/Desktop/IEEE_FPGA/COVID-19_Radiography_Dataset/images"

# =========================
# FUNCTIONS
# =========================

def add_noise(img):
    noise = np.random.normal(0, 0.05, img.shape)
    return np.clip(img + noise, 0, 1)

def median_filter(img):
    img_uint8 = (img * 255).astype(np.uint8)
    filtered = cv2.medianBlur(img_uint8, 3)
    return filtered / 255.0

def load_images(base_path, limit=500):
    images = []
    count = 0

    for file in os.listdir(base_path):
        path = os.path.join(base_path, file)

        img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        img = img / 255.0

        images.append(img)
        count += 1

        if count >= limit:
            break

    return images

# =========================
# LOAD DATA
# =========================

print("Loading images...")
images = load_images(DATASET_PATH, limit=500)

X = []
Y = []

print("Processing images...")

for img in images:
    noisy = add_noise(img)
    preprocessed = median_filter(noisy)

    X.append(preprocessed)
    Y.append(img)

X = np.array(X).reshape(-1, IMG_SIZE, IMG_SIZE, 1)
Y = np.array(Y).reshape(-1, IMG_SIZE, IMG_SIZE, 1)

print("Data shape:", X.shape)

# =========================
# VISUAL CHECK
# =========================

idx = np.random.randint(0, len(X))

plt.figure(figsize=(10,3))

plt.subplot(1,3,1)
plt.title("Original")
plt.imshow(Y[idx].reshape(IMG_SIZE, IMG_SIZE), cmap='gray')

plt.subplot(1,3,2)
plt.title("Input (Noisy + Median)")
plt.imshow(X[idx].reshape(IMG_SIZE, IMG_SIZE), cmap='gray')

plt.subplot(1,3,3)
plt.title("Target")
plt.imshow(Y[idx].reshape(IMG_SIZE, IMG_SIZE), cmap='gray')

plt.show()

# =========================
# MODEL
# =========================

print("Building model...")

model = models.Sequential([
    layers.Conv2D(8, (3,3), activation='relu', padding='same', input_shape=(IMG_SIZE, IMG_SIZE, 1)),
    layers.Conv2D(8, (3,3), activation='relu', padding='same'),
    layers.Conv2D(1, (3,3), activation='sigmoid', padding='same')
])

model.compile(optimizer='adam', loss='mse')

model.summary()

# =========================
# TRAINING
# =========================

print("Training...")
history = model.fit(X, Y, epochs=5, batch_size=16, validation_split=0.1)

# =========================
# TEST OUTPUT
# =========================

pred = model.predict(X[idx].reshape(1, IMG_SIZE, IMG_SIZE, 1))

plt.figure(figsize=(10,3))

plt.subplot(1,3,1)
plt.title("Input")
plt.imshow(X[idx].reshape(IMG_SIZE, IMG_SIZE), cmap='gray')

plt.subplot(1,3,2)
plt.title("Output")
plt.imshow(pred.reshape(IMG_SIZE, IMG_SIZE), cmap='gray')

plt.subplot(1,3,3)
plt.title("Ground Truth")
plt.imshow(Y[idx].reshape(IMG_SIZE, IMG_SIZE), cmap='gray')

plt.show()

# =========================
# SAVE MODEL
# =========================

model.save("xray_denoise_model.h5")
print("Model saved!")

# =========================
# 🔥 NEW PART — WEIGHT EXTRACTION
# =========================

print("\nExtracting weights...")

weights = model.get_weights()

def to_fixed(x, scale=256):
    return np.round(x * scale).astype(int)

fixed_weights = [to_fixed(w) for w in weights]

# =========================
# 🔥 EXTRACT FIRST CONV KERNEL
# =========================

kernel = fixed_weights[0]   # shape: (3,3,1,8)

# Take FIRST filter
kernel_3x3 = kernel[:, :, 0, 0]

print("\nFirst kernel (fixed-point):")
print(kernel_3x3)

# =========================
# 🔥 SAVE AS TEXT (OPTIONAL)
# =========================

with open("kernel.txt", "w") as f:
    for row in kernel_3x3:
        f.write(" ".join(map(str, row)) + "\n")

print("kernel.txt saved")

# =========================
# 🔥 GENERATE VERILOG FILE
# =========================

with open("kernel.vh", "w") as f:
    f.write(f"parameter k0 = {kernel_3x3[0][0]};\n")
    f.write(f"parameter k1 = {kernel_3x3[0][1]};\n")
    f.write(f"parameter k2 = {kernel_3x3[0][2]};\n")
    f.write(f"parameter k3 = {kernel_3x3[1][0]};\n")
    f.write(f"parameter k4 = {kernel_3x3[1][1]};\n")
    f.write(f"parameter k5 = {kernel_3x3[1][2]};\n")
    f.write(f"parameter k6 = {kernel_3x3[2][0]};\n")
    f.write(f"parameter k7 = {kernel_3x3[2][1]};\n")
    f.write(f"parameter k8 = {kernel_3x3[2][2]};\n")

print("kernel.vh generated for Verilog!")
patch = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

kernel = kernel_3x3  # your extracted weights

out = np.sum(patch * kernel)
print("Python conv output:", out)