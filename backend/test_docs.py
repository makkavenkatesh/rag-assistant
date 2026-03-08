import json

with open("backend/docs.json") as f:
    docs = json.load(f)

for doc in docs:
    print(doc["title"], "-", doc["content"])