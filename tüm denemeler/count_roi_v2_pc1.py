import os

base = r"D:\adni\roi_3class_dataset_v2"

for cls in ["AD", "CN", "MCI"]:

    folder = os.path.join(base, cls)

    print(
        cls,
        len(os.listdir(folder))
    )