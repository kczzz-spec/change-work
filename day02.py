# Day 02: list / string 操作與滑動視窗
# 時間 O(n)，空間 O(n)：left 只往右走，每個字元加入/移除各一次
def length_of_longest(words):
    left = 0
    best = 0
    seen = set()
    for i in range(len(words)):
        while words[i] in seen:
            seen.remove(words[left])
            left += 1
        seen.add(words[i])
        best = max(best, len(seen))
    return best

assert length_of_longest('abcabcbb') == 3
assert length_of_longest('bbbbb') == 1
assert length_of_longest('pwwkew') == 3
assert length_of_longest('ab') == 2
assert length_of_longest('dvdf') == 3
print('pass')
