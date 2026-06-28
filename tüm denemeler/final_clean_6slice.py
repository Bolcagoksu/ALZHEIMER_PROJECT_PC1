import os
import nibabel as nib
import numpy as np
import cv2

input_folder = "D:/adni/registered"
output_folder = "D:/adni/final_clean_6slice"

os.makedirs(output_folder, exist_ok=True)

def entropy(img):
    hist = np.histogram(img.flatten(), bins=256)[0]
    hist = hist / np.sum(hist)
    hist = hist[hist > 0]
    return -np.sum(hist * np.log2(hist))

for file in os.listdir(input_folder):
    if ".nii" in file:

        input_path = os.path.join(input_folder, file)
        print("Processing:", input_path)

        img = nib.load(input_path)
        data = img.get_fdata()

        best_entropy = -1
        best_index = 0

        #  EN İYİ SLICE BUL (sagittal)
        for i in range(data.shape[0]):

            slice_img = data[i, :, :]

            norm = (slice_img - np.min(slice_img)) / (np.max(slice_img) - np.min(slice_img) + 1e-8)
            norm = (norm * 255).astype(np.uint8)

            #  FİLTRELER
            if np.mean(norm) < 30:
                continue

            if np.std(norm) < 20:
                continue

            if np.mean(norm) > 220:
                continue

            edges = cv2.Canny(norm, 50, 150)
            if np.sum(edges) < 500:
                continue

            e = entropy(norm)

            if e > best_entropy:
                best_entropy = e
                best_index = i

        #  6 SLICE (best ±3)
        for j in range(best_index - 3, best_index + 3):

            if j < 0 or j >= data.shape[0]:
                continue

            slice_img = data[j, :, :]

            norm = (slice_img - np.min(slice_img)) / (np.max(slice_img) - np.min(slice_img) + 1e-8)
            norm = (norm * 255).astype(np.uint8)

            # tekrar filtre
            if np.mean(norm) < 30:
                continue

            if np.std(norm) < 20:
                continue

            if np.mean(norm) > 220:
                continue

            edges = cv2.Canny(norm, 50, 150)
            if np.sum(edges) < 500:
                continue

            #  resize
            norm = cv2.resize(norm, (128, 128))

            filename = f"{file}_slice_{j}.png"
            cv2.imwrite(os.path.join(output_folder, filename), norm)

print(" TEMİZ 6 SLICE BİTTİ")