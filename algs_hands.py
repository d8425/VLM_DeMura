import cv2
import numpy as np
import os
from PIL import Image

# 暂只使用gain
def dem_gain(offset_path, gain):
    bmp_path = offset2bmp(offset_path, gain)
    return bmp_path



# csv2offset
# offset2bmp
def csv2offset(csv_path):
    base_gray = 32
    gamma = 2.2
    center_size = 500 / 2  # 中心区域半尺寸
    # ================================================================================

    # 1. 读取R/G/B三个csv文件（等价MATLAB readmatrix）
    r = np.loadtxt(os.path.join(csv_path, '2nit_R32.csv'), delimiter=',')
    g = np.loadtxt(os.path.join(csv_path, '2nit_G32.csv'), delimiter=',')
    b = np.loadtxt(os.path.join(csv_path, '2nit_B32.csv'), delimiter=',')

    # 2. 矩阵尺寸匹配与缩放（等价MATLAB imresize + 尺寸判断逻辑）
    # 获取各矩阵的列数（size(r,2)对应MATLAB的第二维）
    r_col, g_col, b_col = r.shape[1], g.shape[1], b.shape[1]
    if r_col == b_col and r_col < g_col:
        # R/B列数少于G，缩放到G的尺寸（skimage.resize默认双线性插值，与MATLAB imresize一致）
        r_exp = np.resize(r, g.shape, order=1, preserve_range=True)  # preserve_range保持数值范围不变
        b_exp = np.resize(b, g.shape, order=1, preserve_range=True)
        g_exp = g
    else:
        # 尺寸一致，直接赋值
        r_exp, g_exp, b_exp = r, g, b

    # 3. 计算中心区域的均值（等价MATLAB mean2，取矩阵中心500x500区域）
    # 注意：MATLAB索引从1开始，Python从0开始，需做偏移修正；end/2对应矩阵行/列的中点
    rows, cols = r_exp.shape  # 三通道缩放后尺寸一致，取其一即可
    mid_row, mid_col = rows // 2, cols // 2  # 矩阵中心坐标（整数）
    # 计算中心区域的行列范围（避免索引越界，与原MATLAB逻辑完全一致）
    row_start = int(mid_row - center_size)
    row_end = int(mid_row + center_size)
    col_start = int(mid_col - center_size)
    col_end = int(mid_col + center_size)

    # 截取中心区域并计算均值（mean()等价MATLAB mean2）
    r_center = r_exp[row_start:row_end, col_start:col_end].mean()
    g_center = g_exp[row_start:row_end, col_start:col_end].mean()
    b_center = b_exp[row_start:row_end, col_start:col_end].mean()

    # 4. 伽马拟合计算A系数（STD_LUM = A*(GRAY/255)^GAMMA 推导）
    Ar = r_center / ((base_gray / 255) ** gamma)
    Ag = g_center / ((base_gray / 255) ** gamma)
    Ab = b_center / ((base_gray / 255) ** gamma)

    # 5. 计算offset矩阵（严格复刻原MATLAB的逐元素运算）
    offsetr = ((r / Ar) ** (1 / gamma)) * 255
    offsetr = -(offsetr - base_gray)

    offsetg = ((g / Ag) ** (1 / gamma)) * 255
    offsetg = -(offsetg - base_gray)

    offsetb = ((b / Ab) ** (1 / gamma)) * 255
    offsetb = -(offsetb - base_gray)

    # 6. 写入结果csv文件（等价MATLAB writematrix，处理实数/浮点型，与原格式一致）
    # real()取实部、astype(float)转双精度，完全匹配MATLAB double(real())
    np.savetxt(os.path.join(csv_path, 'CapRas_005_R.csv'), offsetr.real.astype(float), delimiter=',')
    np.savetxt(os.path.join(csv_path, 'CapRas_005_G.csv'), offsetg.real.astype(float), delimiter=',')
    np.savetxt(os.path.join(csv_path, 'CapRas_005_B.csv'), offsetb.real.astype(float), delimiter=',')

    print("转换完成！结果已保存至：", csv_path)

def offset2bmp(offset_path, coef):
    coefr = coef
    coefg = coef
    coefb = coef
    gray = 32
    # ================================================================================

    # 1. 读取R/G/B偏移矩阵CSV（等价MATLAB readmatrix）
    imgr = np.loadtxt(os.path.join(offset_path, 'CapRas_018_R.csv'), delimiter=',')
    imgg = np.loadtxt(os.path.join(offset_path, 'CapRas_018_G.csv'), delimiter=',')
    imgb = np.loadtxt(os.path.join(offset_path, 'CapRas_018_B.csv'), delimiter=',')

    r,c = imgg.shape

    # 2. 缩放R/B通道至G通道尺寸（等价MATLAB imresize，双线性插值+保持数值范围）
    imgr = cv2.resize(imgr,[c,r])
    imgb = cv2.resize(imgb,[c,r])

    # 3. 创建全零矩阵（等价MATLAB imgg.*0，与G通道同尺寸）
    zero_mat = np.zeros_like(imgg)

    # 4. 计算偏移补偿后的矩阵（严格复刻原MATLAB逐元素运算逻辑）
    imgr = (zero_mat + gray) + coefr * imgr
    imgg = (zero_mat + gray) + coefg * imgg
    imgb = (zero_mat + gray) + coefb * imgb

    # 5. 通道拼接：合并为RGB三通道矩阵（等价MATLAB cat(3, ...)，维度顺序H×W×3）
    w = np.stack([imgr, imgg, imgb], axis=-1)  # axis=-1对应第三维，与MATLAB cat(3)一致

    # 6. 单通道转三通道（仅保留对应通道，其余为0，复刻原MATLAB逻辑）
    imgr_rgb = np.stack([imgr, zero_mat, zero_mat], axis=-1)  # 仅R通道
    imgg_rgb = np.stack([zero_mat, imgg, zero_mat], axis=-1)  # 仅G通道
    imgb_rgb = np.stack([zero_mat, zero_mat, imgb], axis=-1)  # 仅B通道

    # 7. 创建输出文件夹（等价MATLAB exist + mkdir，判断文件夹是否存在）
    output_dir = os.path.join(offset_path, f'gain{coefr}')
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 8. 保存BMP图片（等价MATLAB imwrite(uint8(...))，转为8位无符号整数）
    # 主RGB图
    w_8bit = np.uint8(w)

    # Image.fromarray(w_8bit).save(os.path.join(output_dir, f'coef_{coefr}_{gray}.bmp'))
    # # 单通道RGB图（R/G/B分别保存）
    # r_8bit = np.uint8(imgr_rgb)
    # Image.fromarray(r_8bit).save(os.path.join(output_dir, f'Rcoef_{coefr}_{gray}.bmp'))
    # g_8bit = np.uint8(imgg_rgb)
    # Image.fromarray(g_8bit).save(os.path.join(output_dir, f'Gcoef_{coefr}_{gray}.bmp'))
    # b_8bit = np.uint8(imgb_rgb)
    # Image.fromarray(b_8bit).save(os.path.join(output_dir, f'Bcoef_{coefr}_{gray}.bmp'))

    Image.fromarray(w_8bit).save(os.path.join(output_dir, f'W.bmp'))
    # 单通道RGB图（R/G/B分别保存）
    r_8bit = np.uint8(imgr_rgb)
    Image.fromarray(r_8bit).save(os.path.join(output_dir, f'R.bmp'))
    g_8bit = np.uint8(imgg_rgb)
    Image.fromarray(g_8bit).save(os.path.join(output_dir, f'G.bmp'))
    b_8bit = np.uint8(imgb_rgb)
    Image.fromarray(b_8bit).save(os.path.join(output_dir, f'B.bmp'))

    print(f"处理完成！结果已保存至：{output_dir}")
    return output_dir
