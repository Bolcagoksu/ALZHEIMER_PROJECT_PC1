import os
import cv2

input_folder = "D:/adni/slices"
output_folder = "D:/adni/cropped"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):
    if file.endswith(".png"):

        img_path = os.path.join(input_folder, file)
        img = cv2.imread(img_path, 0)

        if img is None:
            print("OKUNAMADI:", img_path)
            continue

        crop = img[80:180, 60:160]

        cv2.imwrite(os.path.join(output_folder, file), crop)

print("PC1 CROP BİTTİ 🚀")