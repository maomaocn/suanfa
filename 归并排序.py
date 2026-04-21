# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:31
@Author  : robert
@File    : 归并排序.py

"""


def merge_sort(arr):
    if len(arr) <= 1:
        return arr  # 如果列表长度为1或者为空，直接返回

    # 将列表拆分为两半
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # 递归地对左右两半进行归并排序
    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)

    # 合并两个有序的子列表
    return merge(left_half, right_half)


def merge(left, right):
    result = []
    i = j = 0

    # 比较左右两个子列表的元素，将较小的元素放入结果列表
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # 将剩余的元素添加到结果列表
    result.extend(left[i:])
    result.extend(right[j:])

    return result


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", merge_sort(li))
