# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:30
@Author  : robert
@File    : 快速排序.py

"""


def quick_sort(arr):
    # 如果列表为空或只有一个元素，直接返回
    if len(arr) <= 1:
        return arr

    # 选择基准元素，这里选择列表中间的元素
    pivot = arr[len(arr) // 2]

    # 分割数组，使得小于基准元素的放在左边，大于基准元素的放在右边
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # 递归地对左右两侧进行快速排序
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", quick_sort(li))
