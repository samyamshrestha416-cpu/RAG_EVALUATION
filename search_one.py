from common import search

question = input("YOUR QN: ")
rows = search(question , 3)
#num in result 1 2 3
for rank, (source, page_num, content) in enumerate(rows, start = 1):
    print(f"\n{rank}, {source}, page{page_num}")
    print(content[:150])

