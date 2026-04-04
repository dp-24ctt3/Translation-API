import requests

textEng = "A REST API built with FastAPI that performs text translation across multiple language pairs using Facebook's mBART-large-50 model."

textViet = "Một API REST được xây dựng với FastAPI thực hiện dịch chuyển văn bản qua nhiều cặp ngôn ngữ sử dụng mô hình mBART-large-50 của Facebook."

local_url = "http://127.0.0.1:8000"

pinggy_url = ""

payload = {
    "text": textEng,
    "source_lang" : "English",
    "target_lang" : "Vietnamese"
}

response = requests.post(
    local_url + "/predict",
    json=payload
)

print("Response:")
print(response.text + '\n')

if (response.status_code == 200):
    print("Translation:")
    print(response.json()["result"])
