import dashscope

def vlm_f():
    dashscope.api_key = "sk-945842726375471ab96e88facddc7bba"

    # image_path = r"D:\dc\python\yolo8_11\yolov11-master\datasets\panel\images\train\18.jpg"
    # image_path = r"D:\dc\SLOD\Customer_DSCtool_2023_12_12\DSC\coef_1_32.bmp"
    img_path = r"D:\data\SLOD\VLM_DeMura\capture\temp.jpg"

    prompt = "图中是屏体调试效果，Demura后有一个补偿值矩阵，一个功能可以调整补偿值的大小，1以上为增强，1以下为减弱，你帮我调试该功能，实现补偿后屏幕亮度均一性提升，回答时符合以下规则：1.直接给出功能系数(在回答的第一行直接给出，什么都不加，后续回答在下一行) 2.给出几个要点用于后续我再次问你(本次修改系数 + 本次图特征怎么样(哪里发亮/哪里发暗等) + 这次该怎么改)。以下是之前你的调试结果(本次修改系数 + 本次图特征怎么样(哪里发亮/哪里发暗等) + 这次该怎么改，如无则代表是第一次)："
    # prompt = prompt + plus

    response = dashscope.MultiModalConversation.call(
        model="qwen-vl-plus",
        messages=[
            {
                "role": "user",
                "content": [
                    {"image": img_path},
                    {"text": prompt}
                ]
            }
        ]
    )
    coef = response.output.choices[0].message.content[0]['text'][:3]
    prompt += response.output.choices[0].message.content[0]["text"]

    print(response.output.choices[0].message.content)
    print('done')
    return coef, prompt
