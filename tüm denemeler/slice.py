import os
import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt

print("SCRIPT BAŞLADI")

input_folder = r"D:\adni\registered"
output_folder = r"D:\adni\slices"

os.makedirs(output_folder, exist_ok=True)

files = os.listdir(input_folder)
print("Toplam dosya:", len(files))

count = 0

for file in files:
    if ".nii" in file:

        file_path = os.path.join(input_folder, file)
        print("Processing:", file_path)

        img = nib.load(file_path)
        data = img.get_fdata()

        print("Shape:", data.shape)

        mid = data.shape[1] // 2

        for i in range(mid-2, mid+2):
            slice_img = data[:, i, :]

            # NaN temizle
            slice_img = np.nan_to_num(slice_img)

            # normalize
            if np.max(slice_img) > 0:
                slice_img = slice_img / np.max(slice_img)
            else:
                continue

            save_path = os.path.join(output_folder, f"{file}_{i}.png")

            plt.imsave(save_path, slice_img, cmap="gray")

            count += 1

print("Toplam kaydedilen:", count)
print("BİTTİ ")