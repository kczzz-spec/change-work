# Day 01: dict / set 計數與去重
def char_freq(s):
    result = {}
    for ch in s:
        if ch not in result:
            result[ch] = 1
        else:
            result[ch] += 1
    return result

def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:
            return [seen[complement], i]
        seen[x] = i
    return []

def dedupe(nums):
    seen = set()
    ans = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            ans.append(x)
    return ans

def pair_sum(nums, target):
    seen = set()
    ans = set()
    for x in nums:
        complement = target - x
        if complement in seen:
            ans.add(tuple(sorted((x, complement))))
        seen.add(x)
    return ans

assert char_freq('banana') == {'b': 1, 'a': 3, 'n': 2}
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
assert pair_sum([1, 2, 3, 2, 4], 5) == {(1, 4), (2, 3)}
print('pass')
