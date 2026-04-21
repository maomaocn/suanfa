# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/21 15:01
@Author  : robert
@File    : 电话号码的字母组合.py

"""


class Solution:
    def __init__(self):
        # 映射数字到对应的字符集
        self.letterMap = [
            "",  # 0
            "",  # 1
            "abc",  # 2
            "def",  # 3
            "ghi",  # 4
            "jkl",  # 5
            "mno",  # 6
            "pqrs",  # 7
            "tuv",  # 8
            "wxyz"  # 9
        ]
        # 用于存储最终结果
        self.result = []
        # 用于存储当前正在处理的字符串
        self.s = ""

    def backtracking(self, digits, index):
        # 如果索引达到输入字符串的长度，说明已经处理完所有数字，将当前字符串加入结果列表
        if index == len(digits):
            self.result.append(self.s)
            return
        # 将索引处的数字转换为整数
        digit = int(digits[index])
        # 获取对应的字符集
        letters = self.letterMap[digit]
        # 遍历字符集中的每个字符
        for i in range(len(letters)):
            # 处理字符，将其加入当前字符串
            self.s += letters[i]
            # 递归调用，注意索引加1，处理下一个数字
            self.backtracking(digits, index + 1)
            # 回溯，删除最后添加的字符，以便尝试其他字符
            self.s = self.s[:-1]

    def letterCombinations(self, digits):
        # 如果输入字符串为空，直接返回空结果
        if len(digits) == 0:
            return self.result
        # 调用回溯函数，从索引0开始处理
        self.backtracking(digits, 0)
        # 返回最终结果列表
        return self.result


if __name__ == '__main__':
    s=Solution()

    print(s.letterCombinations("23"))