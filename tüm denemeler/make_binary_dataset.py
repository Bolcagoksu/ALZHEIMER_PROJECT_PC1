import os
import shutil

# =========================
# PC1 PATHS
# =========================

input_folder = "D:/adni/labeled_dataset"

output_folder = "D:/adni/binary_dataset"

# =========================
# KLASÖRLER
# =========================

classes = ["AD", "CN"]

for cls in classes:

    src_folder = os.path.join(input_folder, cls)

    dst_folder = os.path.join(output_folder, cls)

    os.makedirs(dst_folder, exist_ok=True)

    for file in os.listdir(src_folder):

        src = os.path.join(src_folder, file)

        dst = os.path.join(dst_folder, file)

        shutil.copy(src, dst)

        print(file, "→", cls)

print(" PC1 BINARY DATASET HAZIR")