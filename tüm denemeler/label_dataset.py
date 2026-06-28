import os
import shutil
import pandas as pd
import re

# =========================
# PC1 PATHS
# =========================

image_folder = "D:/adni/final_dataset"

csv_path = "D:/adni/ADNI1_Complete_3Yr_1.5T_5_09_2026.csv"

output_folder = "D:/adni/labeled_dataset"

# =========================
# CSV OKU
# =========================

df = pd.read_csv(csv_path)

# =========================
# LABEL KLASÖRLERİ
# =========================

groups = ["AD", "CN", "MCI"]

for g in groups:

    os.makedirs(os.path.join(output_folder, g), exist_ok=True)

# =========================
# SUBJECT → LABEL MAP
# =========================

label_dict = {}

for _, row in df.iterrows():

    subject = str(row["Subject"]).strip()

    group = str(row["Group"]).strip()

    label_dict[subject] = group

# =========================
# PNG DOSYALARINI GEZ
# =========================

for file in os.listdir(image_folder):

    if file.endswith(".png"):

        # subject id bul
        match = re.search(r"(\d+_S_\d+)", file)

        if match:

            subject_id = match.group(1)

            if subject_id in label_dict:

                group = label_dict[subject_id]

                if group in groups:

                    src = os.path.join(image_folder, file)

                    dst = os.path.join(output_folder, group, file)

                    shutil.copy(src, dst)

                    print(file, "→", group)

print(" PC1 LABEL DATASET HAZIR")