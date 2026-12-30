import psycopg
from common import DATABASE_URL

with psycopg.connect(DATABASE_URL) as conn:
    rows = conn.execute(
        "SELECT source, page_num , content FROM chunks "
        "ORDER BY source, page_num , chunk_index"
    ).fetchall()

with open("chunks.txt", "w", encoding="utf-8") as file:
    for source, page_num, content in rows:
        file.write(f"==={source} | page {page_num} ===\n ")
        file.write(content + "\n\n")

print(f"wrote{len(rows)} chunks to chunks.txt")