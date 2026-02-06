import os.path
import subprocess
import shutil
import cv2

def img_CP_PH(img, tool_path, img_path):
    # moving img
    shutil.move(img_path + '\\R.bmp', tool_path + '\\' + '01_original_pic' + '\\R.bmp')
    shutil.move(img_path + '\\G.bmp', tool_path + '\\' + '01_original_pic' + '\\G.bmp')
    shutil.move(img_path + '\\B.bmp', tool_path + '\\' + '01_original_pic' + '\\B.bmp')
    shutil.move(img_path + '\\W.bmp', tool_path + '\\' + '01_original_pic' + '\\W.bmp')

    # saving
    # name = 'G.bmp'
    # path = tool_path+'/'+'01_original_pic'+'/'+name
    # cv2.imwrite(path, img)

    # compress start
    bat_path = tool_path+'/'+'run.bat'
    if not os.path.exists(bat_path):
        raise FileNotFoundError(f"compress bat not found")

    result = subprocess.run(
        bat_path,
        shell=True,
        check=True,
        # 核心修复：指定工作目录为bat所在文件夹，模拟双击执行环境
        cwd=tool_path,
        # 可选：捕获输出，方便排查问题
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="gbk"
    )

    # subprocess.run(tool_path+"\\run.bat", shell=True, check=True)

    # print(f"compress state: {result.stdout}")
