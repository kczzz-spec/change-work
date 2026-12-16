# Day 10: 資料建模 - 粒度、事實/維度表與增量
# 設計寫在這裡:
# posts 粒度/主鍵:
# comments 粒度/主鍵:
# authors/platforms 維度:
# 增量方式 (watermark/upsert/遲到資料):
# 怎麼保證不重不漏:
import sqlite3
con = sqlite3.connect(':memory:')
# TODO: ON CONFLICT upsert 小範例, 驗證重跑不重複
