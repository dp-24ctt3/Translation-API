import requests

# input = """ New York (CNN)When Liana Barrientos was 23 years old, she got married in Westchester County, New York.
# A year later, she got married again in Westchester County, but to a different man and without divorcing her first husband.
# """
text = "hello, world!"

base_url = "http://127.0.0.1:8000/"

payload = {
    "text": text,
    "source_lang" : "English",
    "target_lang" : "Vietnamese"
}

response = requests.post(
    base_url + "predict",
    json=payload
)

# response = requests.get(
#     base_url + method
# )
print(response.text)

i = {
    "input": "hello, world!", 
    "result": ["Xin chào, thế giới!"], 
    "source_language": "English", 
    "target_language": "Vietnamese"
}