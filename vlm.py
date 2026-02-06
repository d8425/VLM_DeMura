import dashscope

def vlm_f():
    dashscope.api_key = "your key"


    img_path = r"your image"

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


