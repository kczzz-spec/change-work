# Day 03: generator 與串流處理（與 90 天空間同日任務一致）
# 步驟 1: 產生 comments.txt 共 100000 行，每 100 行有 1 行含「退款」
# 步驟 2: read_lines(path) 用 yield 逐行給出；
#         count_keyword(path, keyword) -> tuple[int, int] 統計總行數與含關鍵字行數
#         全程不 read() 整檔、不把檔案全載入記憶體
# 步驟 3: 比較 list(open(...)) 與 generator 的記憶體差異
# 結果: assert (100000, 1000) pass；list=800984 bytes, generator=232 bytes

import sys

def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            yield line

def count_keyword(path, keyword):
    total = 0
    count = 0
    for line in read_lines(path):
        total += 1
        if keyword in line:
            count += 1
    return total, count

with open("comments.txt", "w", encoding="utf-8") as f:
    for i in range(100000):
        if i % 100 == 0:
            f.write("我要退款\n")
        else:
            f.write("你好我是\n")

assert count_keyword("comments.txt", "退款") == (100000, 1000)
print("pass")

lines = list(open("comments.txt", encoding="utf-8"))
print("list:", sys.getsizeof(lines))
print("generator:", sys.getsizeof(read_lines("comments.txt")))
