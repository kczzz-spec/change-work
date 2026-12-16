# Day 09: SQL window function (sqlite3 練習)
import sqlite3
con = sqlite3.connect(':memory:')
# TODO: 延續 Day 08 的表
# 查詢 1: row_number 每平台最新一則
# 查詢 2: lag 每日量與前日差
# 查詢 3: rank 每位作者留言數前 3
