import cv2
import numpy as np
import torch
import torch.nn as nn

from torchvision import models, transforms

from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.image import show_cam_on_image

# ==================================
# DEVICE
# ==================================

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

# ==================================
# MODEL
# ==================================

model = models.resnet18()

num_features = model.fc.in_features

model.fc = nn.Sequential(
    nn.Dropout(0.4),
    nn.Linear(num_features, 3)
)

model.load_state_dict(
    torch.load(
        r"C:\Users\zeynep\final_stack_resnet18_pc1.pth",
        map_location=device
    )
)

model.eval()
model.to(device)

# ==================================
# IMAGE
# ==================================

image_path = r"D:\adni\stack_3class_split\test\AD\reg_ADNI_018_S_0335_MR_MPR____N3__Scaled_2_Br_20081001134853306_S23016_I118777.nii_z79_stack1.png"

img = cv2.imread(image_path)

img = cv2.cvtColor(
    img,
    cv2.COLOR_BGR2RGB
)

rgb_img = img.astype(np.float32) / 255.0

transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Resize((224,224))
])

input_tensor = transform(img).unsqueeze(0).to(device)

# ==================================
# GRADCAM
# ==================================

target_layers = [model.layer4[-1]]

cam = GradCAM(
    model=model,
    target_layers=target_layers
)

grayscale_cam = cam(
    input_tensor=input_tensor
)[0]

rgb_img = cv2.resize(
    rgb_img,
    (224,224)
)

visualization = show_cam_on_image(
    rgb_img,
    grayscale_cam,
    use_rgb=True
)

cv2.imwrite(
    "gradcam_pc1.png",
    cv2.cvtColor(
        visualization,
        cv2.COLOR_RGB2BGR
    )
)

print("GRADCAM KAYDEDILDI")