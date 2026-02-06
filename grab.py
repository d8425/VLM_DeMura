# grab
import cv2

def grab_camera():
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        raise Exception(f"without camera")
    # 2. 循环读取摄像头帧数据，实现实时预览
    while 0:
        # 读取一帧画面：ret为读取成功标志，frame为图像数据（numpy数组格式）
        ret, frame = cap.read()

        # 读取失败则退出循环
        if not ret:
            print("无法获取画面帧")
            break

        # 显示实时画面（窗口名：Camera，画面数据：frame）
        cv2.imshow("Camera", frame)

        # 键盘监听：等待1ms输入
        key = cv2.waitKey(1) & 0xFF
        # 按 s 键：保存当前帧为图片
        if key == ord('s'):
            cv2.imwrite("capture_image.jpg", frame)
            print("已保存图像：capture_image.jpg")
        # 按 q 键：退出程序
        if key == ord('q'):
            break

    ret, frame = cap.read()

    # 3. 释放资源（必须执行，避免摄像头被占用）
    cap.release()
    cv2.destroyAllWindows()

    # saving for vlm
    cv2.imwrite('./temp_frame.png', frame)
    return frame