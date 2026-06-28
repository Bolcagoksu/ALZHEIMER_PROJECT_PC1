import os

base = r"D:\adni\roi_3class_dataset"

for cls in ["AD","CN","MCI"]:

    folder = os.path.join(base, cls)

    count = len([
        f for f in os.listdir(folder)
        if f.endswith(".png")
    ])

    print(f"{cls}: {count}")