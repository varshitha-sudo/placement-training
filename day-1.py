# user = {
#     "name": "prakruthi",
#     "city": "hassan",
#     "order": "tea"
# }

# print(f"hello {user['name']}")
# print(f"delivering {user['order']} to {user['city']}")

# user = {
#     "usrname": "prakruthi",
#     "followers": 2000,
#     "likes": "1000k"
# }

# print(f"hello {user['usrname']}")
# print(f"instagram {user['likes']}")

# from transformers import pipeline
# classifier = pipeline("sentiment-analysis")
# result = classifier("i love eating idly in coorg")
# print(result)

# from transformers import pipeline
# generator = pipeline("text-generation", model="gpt2")
# output = generator("Artificial intelligence will", max_length=40)
# print(output[0]["generated_text"])