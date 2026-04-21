# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/22 9:52
@Author  : robert
@File    : 快乐数.py


「快乐数」定义为：对于一个正整数，每一次将该数替换为它每个位置上的数字的平方和，然后重复这个过程直到这个数变为 1，也可能是 无限循环 但始终变不到 1。如果 可以变为  1，那么这个数就是快乐数。

如果 n 是快乐数就返回 True ；不是，则返回 False 。

示例：

输入：19
输出：true
解释：
1^2 + 9^2 = 82
8^2 + 2^2 = 68
6^2 + 8^2 = 100
1^2 + 0^2 + 0^2 = 1
"""


# class Solution:
#     def isHappy(self, n: int) -> bool:
#         record = set()
#
#         while True:
#             n = self.get_sum(n)
#             if n == 1:
#                 return True
#             # 如果中间结果重复出现，说明陷入死循环了，该数不是快乐数
#             if n in record:
#                 return False
#             else:
#                 record.add(n)
#
#     # 辅助函数，计算一个数字中各位数字的平方和
#     def get_sum(self, n: int) -> int:
#         new_num = 0
#         # 持续迭代，直到数字中没有数字
#         while n:
#             # 将数字除以10，得到商和余数
#             n, r = divmod(n, 10)
#             # 将余数的平方加到新数字上
#             new_num += r ** 2
#
#         # 返回各位数字的平方和
#         return new_num


class Solution:
    def isHappy(self, n: int) -> bool:
        seen = []
        while n != 1:
            n = sum(int(i) ** 2 for i in str(n))
            if n in seen:
                return False
            seen.append(n)
        return True


if __name__ == '__main__':
    s = Solution()

    print(s.isHappy(119))
