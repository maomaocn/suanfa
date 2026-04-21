# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/22 9:19
@Author  : robert
@File    : 赎金信.py
给定一个赎金信 (ransom) 字符串和一个杂志(magazine)字符串，判断第一个字符串 ransom 能不能由第二个字符串 magazines 里面的字符构成。如果可以构成，返回 true ；否则返回 false。

(题目说明：为了不暴露赎金信字迹，要从杂志上搜索各个需要的字母，组成单词来表达意思。杂志字符串中的每个字符只能在赎金信字符串中使用一次。)
注意：
你可以假设两个字符串均只含有小写字母。
canConstruct("a", "b") -> false
canConstruct("aa", "ab") -> false
canConstruct("aa", "aab") -> true
"""

from collections import defaultdict

from collections import defaultdict


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # 创建一个defaultdict用于存储杂志中字符的频率
        hashmap = defaultdict(int)

        # 遍历杂志中的每个字符
        for x in magazine:
            # 更新每个字符在杂志中的频率计数
            hashmap[x] += 1

        # 遍历勒索信中的每个字符
        for x in ransomNote:
            # 获取当前字符在hashmap中的频率计数
            value = hashmap.get(x)

            # 检查字符是否不在hashmap中或其计数是否为零
            if not value or value == 0:
                # 如果任一条件为真，表示无法构建勒索信
                return False
            else:
                # 减少hashmap中字符的频率计数
                hashmap[x] -= 1

        # 如果循环完成，表示勒索信中的所有字符都可以从杂志中构建
        return True


# 字典
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        counts = {}  # 用于存储magazine中字符频率的字典

        # 遍历magazine中的每个字符，更新字符频率计数
        for c in magazine:
            counts[c] = counts.get(c, 0) + 1

        # 遍历ransomNote中的每个字符
        for c in ransomNote:
            # 检查字符是否不在counts中或其计数是否为零
            if c not in counts or counts[c] == 0:
                # 如果任一条件为真，表示无法构建ransomNote
                return False
            counts[c] -= 1  # 减少counts中字符的频率计数

        # 如果第二个循环完成而没有返回False，则表示ransomNote中的所有字符都可以从magazine中构建
        return True


# 使用Counter
from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # 使用Counter类来统计字符频率，并比较两者的差异
        # 如果结果是空Counter，表示ransomNote中的字符可以从magazine中构建
        result = Counter(ransomNote) - Counter(magazine)
        return not result


# 使用 count
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        return all(ransomNote.count(c) <= magazine.count(c) for c in set(ransomNote))


# 集合判断子集法
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        return set(Counter(ransomNote).items()).issubset(set(Counter(magazine).items()))


if __name__ == '__main__':
    s = Solution()

    print(s.canConstruct("a", "b"))
    print(s.canConstruct("aa", "ab"))
    print(s.canConstruct("aa", "aab"))
