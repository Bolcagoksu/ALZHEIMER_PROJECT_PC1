import timm

model = timm.create_model(
    "efficientnet_b0",
    pretrained=True,
    num_classes=3
)

print("Model yüklendi.")