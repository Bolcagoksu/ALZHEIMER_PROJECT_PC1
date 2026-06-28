import cv2

img = cv2.imread(
    r"D:\adni\final_dataset\reg_ADNI_002_S_0295_MR_MPR__GradWarp__B1_Correction__N3__Scaled_2_Br_20081001114556321_S13408_I118671.nii_z80_x96.png",
    cv2.IMREAD_GRAYSCALE
)

print("Shape:", img.shape)

img_color = cv2.cvtColor(
    img,
    cv2.COLOR_GRAY2BGR
)

x1 = 35
x2 = 95

y1 = 45
y2 = 105

cv2.rectangle(
    img_color,
    (x1, y1),
    (x2, y2),
    (255,255,255),
    2
)

cv2.imwrite(
    "roi_check.png",
    img_color
)

print("Kaydedildi")