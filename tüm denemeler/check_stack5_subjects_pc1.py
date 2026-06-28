import os
import re

folder = r"D:\adni\roi_3class_dataset"

for cls in ["AD", "CN", "MCI"]:

    class_folder = os.path.join(folder, cls)

    for file in os.listdir(class_folder):

        if "002_S_0295" in file:

            print(cls, file)