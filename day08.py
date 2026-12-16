# Day 08: SQL JOIN / GROUP BY / HAVING (sqlite3 練習)
import sqlite3
con = sqlite3.connect(':memory:')
# TODO: 建 posts/comments 小表, 塞資料
# 查詢 1: 各平台每日留言量
# 查詢 2: 活躍作者排行
# 查詢 3: LEFT JOIN 找沒有留言的貼文
