# Day 03: generator 與串流處理（與 90 天空間同日任務一致）
# 步驟 1: 產生 comments.txt 共 100000 行，每 100 行有 1 行含「退款」
# 步驟 2: read_lines(path) 用 yield 逐行給出；
#         count_keyword(path, keyword) -> tuple[int, int] 統計總行數與含關鍵字行數
#         全程不 read() 整檔、不把檔案全載入記憶體
# 步驟 3: 用 tracemalloc 或簡單 print 比較 list(open(...)) 與 generator 的記憶體差異，記一個數字
# 完成標準: 統計正確；能講出 generator 是 lazy evaluation、
#           什麼時候不該用（需要隨機存取／重複迭代時）

def read_lines(path):
    # TODO: yield 逐行給出
    pass

def count_keyword(path, keyword):
    # TODO: 回傳 (total, keyword_count)
    pass

# assert count_keyword("comments.txt", "退款") == (100000, 1000)
# print('pass')
