import dashscope

def vlm_f():
    dashscope.api_key = "your key"

    # image_path = r"D:\dc\python\yolo8_11\yolov11-master\datasets\panel\images\train\18.jpg"
    # image_path = r"D:\dc\SLOD\Customer_DSCtool_2023_12_12\DSC\coef_1_32.bmp"
    img_path = r"D:\data\SLOD\VLM_DeMura\capture\temp.jpg"

    prompt = "your vlm prompt"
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

