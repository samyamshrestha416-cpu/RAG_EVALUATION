# it is used to evalute or check if ans came from same pdf and same page no or not


import json
import time
from common import search

K_VALUES = [1, 3 , 5]

with open("questions.json", encoding="utf-8")as file:
    questions = json.load(file)

hits = {1: 0, 3: 0, 5: 0}
misses = []
for item in questions:
    rows = search(item["question"], 5)
    found = [(source, page_num) for source, page_num, content in rows]
    correct = (item["source"], item["page"])
    for k in K_VALUES:
        if correct in found[:k]:
            hits[k] += 1
        if correct not in found: 
            misses.append(item["question"])
        time.sleep(1)

total = len(questions)
print(f"\nResults on {total} questions")
for k in K_VALUES:
    # :.0% turns 0.8 into 80%
    print(f"recall@{k}: {hits[k]}/{total} = {hits[k] / total:.0%}")
# print the heading for the failures
print("\nMissed even in top 5:")
# print each failed question
for question in misses:
    # a dash in front makes it a list
    print("-", question)
