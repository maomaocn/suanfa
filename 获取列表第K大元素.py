# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/21 13:47
@Author  : robert
@File    : 获取列表第K大元素.py

"""


def find_kth_largest(nums, k):
    """
    获取列表中第 k 大的元素

    Parameters:
    - nums (list): 输入的列表
    - k (int): 要找的第 k 大的元素位置

    Returns:
    int: 第 k 大的元素值
    """
    if not nums or k <= 0 or k > len(nums):
        return None

    for i in range(len(nums)):
        max_index = i
        for j in range(i + 1, len(nums)):
            if nums[j] > nums[max_index]:
                max_index = j

        nums[i], nums[max_index] = nums[max_index], nums[i]

        if i == k - 1:
            return nums[i]


# 示例用法
my_list = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
k_value = 5
result = find_kth_largest(my_list, k_value)

print(f"The {k_value}th largest element is: {result}")
