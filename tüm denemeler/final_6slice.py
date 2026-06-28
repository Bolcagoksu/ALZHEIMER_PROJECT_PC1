import os
import nibabel as nib
import numpy as np
import cv2

input_folder = "D:/adni/registered"
output_folder = "D:/adni/final_6slice"

os.makedirs(output_folder, exist_ok=True)

def entropy(img):
    hist = np.histogram(img.flatten(), bins=256)[0]
    hist = hist / np.sum(hist)
    hist = hist[hist > 0]
    return -np.sum(hist * np.log2(hist))

for file in os.listdir(input_folder):
    if ".nii" in file:

        img = nib.load(os.path.join(input_folder, file))
        data = img.get_fdata()

        best_entropy = -1
        best_index = 0

        #  en iyi slice bul
        for i in range(data.shape[0]):  # sagittal
            slice_img = data[i, :, :]

            norm = (slice_img - np.min(slice_img)) / (np.max(slice_img) - np.min(slice_img) + 1e-8)
            norm = (norm * 255).astype(np.uint8)

            if np.mean(norm) < 20:
                continue

            e = entropy(norm)

            if e > best_entropy:
                best_entropy = e
                best_index = i

        #  6 slice (best ±3)
        for j in range(best_index - 3, best_index + 3):

            if j < 0 or j >= data.shape[0]:
                continue

            slice_img = data[j, :, :]

            norm = (slice_img - np.min(slice_img)) / (np.max(slice_img) - np.min(slice_img) + 1e-8)
            norm = (norm * 255).astype(np.uint8)

            if np.mean(norm) < 20:
                continue

            norm = cv2.resize(norm, (128, 128))

            filename = f"{file}_slice_{j}.png"
            cv2.imwrite(os.path.join(output_folder, filename), norm)

print("6 SLICE (entropy) BİTTİ ")