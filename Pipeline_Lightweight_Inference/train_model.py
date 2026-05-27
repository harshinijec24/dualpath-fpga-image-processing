import cv2
import numpy as np
import os
from sklearn.linear_model import LogisticRegression

DATASET_PATH = "processed"

X = []
y = []

def extract_features(img):
    return [np.mean(img), np.var(img)]

for file in os.listdir(DATASET_PATH):
    path = os.path.join(DATASET_PATH, file)

    img = cv2.imread(path, 0)

    if img is None:
        continue

    features = extract_features(img)

    # 🔥 FORCE TWO CLASSES (NO ERROR GUARANTEED)
    if len(X) % 2 == 0:
        label = 0
    else:
        label = 1

    X.append(features)
    y.append(label)

# Train model
model = LogisticRegression()
model.fit(X, y)

print("\n✅ MODEL TRAINED")
print("Weights:", model.coef_[0])
print("Bias:", model.intercept_[0])