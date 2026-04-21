# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/21 15:39
@Author  : robert
@File    : 最小花费爬楼梯.py
给你一个整数数组 cost ，其中 cost[i] 是从楼梯第 i 个台阶向上爬需要支付的费用。一旦你支付此费用，即可选择向上爬一个或者两个台阶。

你可以选择从下标为 0 或下标为 1 的台阶开始爬楼梯。

请你计算并返回达到楼梯顶部的最低花费。
 cost = [10, 15, 20]
 总花费 15

cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]
 总花费 6

"""

# 方法一
from typing import List


class Solution:
    def minCostClimbingStairs(self, cost):
        dp0 = 0  # 初始化表示走到前两步时的最小花费为0
        dp1 = 0  # 初始化表示走到前一步时的最小花费为0

        for i in range(2, len(cost) + 1):
            if i <= cost.__len__():
                # 计算走到当前步的最小花费，选择走到前一步或前两步中花费较小的一条路径
                dpi = min(dp1 + cost[i - 1], dp0 + cost[i - 2])
                dp0 = dp1  # 更新前两步的最小花费
                dp1 = dpi  # 更新前一步的最小花费

        return dp1  # 返回走到最后一步的最小花费


# 方法二
class Solution:
    def minCostClimbingStairs(self, cost):
        # 创建一个长度为 len(cost) + 1 的数组，用于存储到达每个台阶的最小花费
        dp = [0] * (len(cost) + 1)
        dp[0] = 0  # 初始化表示走到前两步时的最小花费为0
        dp[1] = 0  # 初始化表示走到前一步时的最小花费为0

        # 遍历每个台阶，计算到达当前台阶的最小花费
        for i in range(2, cost.__len__() + 1):
            if i <= cost.__len__():
                # 计算走到当前台阶的最小花费，选择走到前一步或前两步中花费较小的一条路径
                dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])

        return dp[cost.__len__()]  # 返回走到最后一个台阶的最小花费


# 方法三
# class Solution:
#     def minCostClimbingStairs(self, cost: List[int]) -> int:
#         dp = [0] * len(cost)
#         dp[0] = cost[0]  # 第一步有花费
#         dp[1] = cost[1]
#         for i in range(2, len(cost)):
#             dp[i] = min(dp[i - 1], dp[i - 2]) + cost[i]
#         # 注意最后一步可以理解为不用花费，所以取倒数第一步，第二步的最少值
#         return min(dp[-1], dp[-2])


# 方法四
# class Solution:
#     def minCostClimbingStairs(self, cost: List[int]) -> int:
#         n = len(cost)
#         prev_1 = cost[0]  # 前一步的最小花费
#         prev_2 = cost[1]  # 前两步的最小花费
#         for i in range(2, n):
#             current = min(prev_1, prev_2) + cost[i]  # 当前位置的最小花费
#             prev_1, prev_2 = prev_2, current  # 更新前一步和前两步的最小花费
#         return min(prev_1, prev_2)  # 最后一步可以理解为不用花费，取倒数第一步和第二步的最少值


if __name__ == '__main__':
    s = Solution()
    cost = [10, 15, 20]
    # cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]
    print(s.minCostClimbingStairs(cost))
