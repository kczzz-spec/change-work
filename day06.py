# Day 06: decorator 與 context manager
# 題目 1: retry(times) decorator, 失敗自動重試, 用 functools.wraps
# 題目 2: timed context manager, 結束 print 花費秒數
import functools, time
from contextlib import contextmanager

def retry(times):
    # TODO
    pass

@contextmanager
def timed():
    # TODO
    yield
