import img_compress_push
import vlm
import cv2
import algs_hands
import grab
import matplotlib.pyplot as plt
import numpy as np

# 1.PG on
# driver_PG

# 2.grab
# img = grab.grab_camera()
img = cv2.imread(r"D:\data\SLOD\VLM_DeMura\capture\temp.jpg")

# 3.vlm
coef, vlm_rt = vlm.vlm_f()
# vlm_rt = [{'text': '0.95'}]
print(vlm_rt)

# 4.algorithms
offset_path = r"D:\data\SLOD\VLM_DeMura"
bmp_path = algs_hands.dem_gain(offset_path, np.array(float(coef[0]["text"])))

# 5.compress
img_compress_push.img_CP_PH(img,"D:\data\SLOD\8bit_comp\Customer_DSCtool_2023_12_12\DSC", bmp_path)
