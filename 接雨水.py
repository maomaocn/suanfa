# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/21 16:13
@Author  : robert
@File    : 接雨水.py

"""

from typing import List


# 暴力解法
class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0  # 初始化总雨水量为0

        # 遍历每个柱子
        for i in range(len(height)):
            # 跳过首尾柱子，因为它们无法存储雨水
            if i == 0 or i == len(height) - 1:
                continue

            # 初始化左右两侧柱子的高度为当前柱子的相邻柱子的高度
            lHight = height[i - 1]
            rHight = height[i + 1]

            # 寻找左侧柱子中的最高柱子
            for j in range(i - 1):
                if height[j] > lHight:
                    lHight = height[j]

            # 寻找右侧柱子中的最高柱子
            for k in range(i + 2, len(height)):
                if height[k] > rHight:
                    rHight = height[k]

            # 计算当前柱子能够存储的雨水量
            res1 = min(lHight, rHight) - height[i]

            # 如果雨水量大于0，则累加到总雨水量中
            if res1 > 0:
                res += res1

        return res  # 返回总雨水量


# 双指针法
class Solution:
    def trap(self, height: List[int]) -> int:
        # 初始化左右两侧最高柱子的数组
        leftheight, rightheight = [0] * len(height), [0] * len(height)

        # 初始化第一个柱子的左侧最高柱子高度为第一个柱子的高度
        leftheight[0] = height[0]

        # 计算每个柱子的左侧最高柱子高度
        for i in range(1, len(height)):
            leftheight[i] = max(leftheight[i - 1], height[i])

        # 初始化最后一个柱子的右侧最高柱子高度为最后一个柱子的高度
        rightheight[-1] = height[-1]

        # 计算每个柱子的右侧最高柱子高度（从右向左遍历）
        for i in range(len(height) - 2, -1, -1):
            rightheight[i] = max(rightheight[i + 1], height[i])

        result = 0  # 初始化总雨水量为0

        # 遍历每个柱子，计算当前柱子能够存储的雨水量，并累加到总雨水量中
        for i in range(0, len(height)):
            summ = min(leftheight[i], rightheight[i]) - height[i]
            result += summ

        return result  # 返回总雨水量


# 单调栈法
class Solution:
    def trap(self, height: List[int]) -> int:
        # 单调栈
        '''
        单调栈是按照 行 的方向来计算雨水
        从栈顶到栈底的顺序：从小到大
        通过三个元素来接水：栈顶，栈顶的下一个元素，以及即将入栈的元素
        雨水高度是 min(凹槽左边高度, 凹槽右边高度) - 凹槽底部高度
        雨水的宽度是 凹槽右边的下标 - 凹槽左边的下标 - 1（因为只求中间宽度）
        '''
        # stack储存index，用于计算对应的柱子高度
        stack = [0]
        result = 0

        # 遍历每个柱子，计算能够存储的雨水量
        for i in range(1, len(height)):
            # 情况一：当前柱子高度小于栈顶的柱子高度，入栈
            if height[i] < height[stack[-1]]:
                stack.append(i)

            # 情况二：当前柱子高度和栈顶一致，出栈并更新栈顶
            elif height[i] == height[stack[-1]]:
                stack.pop()
                stack.append(i)

            # 情况三：当前柱子高度大于栈顶的柱子高度
            else:
                # 抛出所有较低的柱子
                while stack and height[i] > height[stack[-1]]:
                    # 栈顶就是中间的柱子：储水槽，就是凹槽的地步
                    mid_height = height[stack[-1]]
                    stack.pop()
                    if stack:
                        right_height = height[i]
                        left_height = height[stack[-1]]
                        # 两侧的较矮一方的高度 - 凹槽底部高度
                        h = min(right_height, left_height) - mid_height
                        # 凹槽右侧下标 - 凹槽左侧下标 - 1: 只求中间宽度
                        w = i - stack[-1] - 1
                        # 体积：高乘宽
                        result += h * w
                stack.append(i)  # 将当前柱子入栈，作为新的左侧边界

        return result  # 返回总雨水量


# 单调栈压缩版
class Solution:
    def trap(self, height: List[int]) -> int:
        stack = [0]  # 初始化单调递减栈，用于存储柱子的下标
        result = 0  # 初始化总雨水量为0

        # 遍历每个柱子
        for i in range(1, len(height)):
            # 当当前柱子高度大于栈顶的柱子高度时，表示形成凹槽，可以接雨水
            while stack and height[i] > height[stack[-1]]:
                mid_height = stack.pop()  # 弹出栈顶，即当前凹槽的底部柱子

                if stack:
                    # 雨水高度是 min(凹槽左侧高度, 凹槽右侧高度) - 凹槽底部高度
                    h = min(height[stack[-1]], height[i]) - height[mid_height]
                    # 雨水宽度是 凹槽右侧的下标 - 凹槽左侧的下标 - 1
                    w = i - stack[-1] - 1
                    # 累计总雨水体积
                    result += h * w

            stack.append(i)  # 将当前柱子下标入栈，作为新的左侧边界

        return result  # 返回总雨水量


if __name__ == '__main__':
    height = [4, 2, 0, 3, 2, 5]
    s = Solution()
    print(s.trap(height))
