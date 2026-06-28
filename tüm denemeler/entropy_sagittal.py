import os
import nibabel as nib
import numpy as np
import cv2

# 📌 GİRİŞ ÇIKIŞ
input_folder = "D:/adni/registered"
output_folder = "D:/adni/best_slices"

os.makedirs(output_folder, exist_ok=True)

# 📌 ENTROPY FONKSİYONU
def entropy(img):
    hist = np.histogram(img.flatten(), bins=256)[0]
    hist = hist / np.sum(hist)
    hist = hist[hist > 0]
    return -np.sum(hist * np.log2(hist))

# 📌 TÜM MR DOSYALARINI GEZ
for file in os.listdir(input_folder):
    if ".nii" in file:

        input_path = os.path.join(input_folder, file)
        print("Processing:", input_path)

        img = nib.load(input_path)
        data = img.get_fdata()

        best_entropy = -1
        best_slice = None
        best_index = 0

        # 🎯 SAGITTAL (yandan)
        for i in range(data.shape[0]):

            slice_img = data[i, :, :]

            # normalize
            norm = (slice_img - np.min(slice_img)) / (np.max(slice_img) - np.min(slice_img) + 1e-8)
            norm = (norm * 255).astype(np.uint8)

            e = entropy(norm)

            if e > best_entropy:
                best_entropy = e
                best_slice = norm
                best_index = i

        # 📌 KAYDET
        filename = f"{file}_BEST_{best_index}.png"
        cv2.imwrite(os.path.join(output_folder, filename), best_slice)

        print(file, "→ best slice:", best_index)

print("PC1 ENTROPY SAGITTAL BİTTİ 🚀")