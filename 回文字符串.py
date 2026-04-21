# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/21 16:50
@Author  : robert
@File    : 回文字符串.py
给定一个字符串，你的任务是计算这个字符串中有多少个回文子串。

具有不同开始位置或结束位置的子串，即使是由相同的字符组成，也会被视作不同的子串。

示例 1：

输入："abc"
输出：3
解释：三个回文子串: "a", "b", "c"
示例 2：

输入："aaa"
输出：6
解释：6个回文子串: "a", "a", "a", "aa", "aa", "aaa"
提示：输入的字符串长度不会超过 1000 。
"""


# class Solution:
#     def countSubstrings(self, s: str) -> int:
#         # 初始化二维数组 dp，表示从 i 到 j 的子串是否是回文串
#         dp = [[False] * len(s) for _ in range(len(s))]
#         result = 0  # 初始化回文子串的数量为0
#
#         # 遍历字符串，注意逆序遍历
#         for i in range(len(s) - 1, -1, -1):
#             for j in range(i, len(s)):
#                 # 如果字符 i 和 j 相等
#                 if s[i] == s[j]:
#                     # 情况一：单个字符是回文串
#                     # 情况二：两个相邻的字符相等是回文串
#                     if j - i <= 1:
#                         result += 1
#                         dp[i][j] = True
#                     # 情况三：子串 s[i+1:j-1] 是回文串
#                     elif dp[i + 1][j - 1]:
#                         result += 1
#                         dp[i][j] = True
#
#         return result  # 返回回文子串的数量


class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        n = len(s)
        # dp[i][j] 表示 s[i:j+1] 是否是回文串
        dp = [[False] * n for _ in range(n)]
        max_len = 1  # 记录最长回文子串的长度
        start = 0  # 记录最长回文子串的起始位置

        # 初始化：所有单个字符都是回文串
        for i in range(n):
            dp[i][i] = True

        # 遍历字符串
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j]:
                    # 情况一：单个字符
                    # 情况二：两个相邻的字符
                    if j - i <= 1:
                        dp[i][j] = True
                    # 情况三：子串 s[i+1:j-1] 是回文串
                    elif dp[i + 1][j - 1]:
                        dp[i][j] = True

                    # 如果是回文串，检查是否是最长的
                    if dp[i][j] and j - i + 1 > max_len:
                        max_len = j - i + 1
                        start = i

        return s[start:start + max_len]

if __name__ == '__main__':
    s = Solution()
    a = "aaabccba"
    print(s.longestPalindrome(a))
