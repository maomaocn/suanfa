# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:23
@Author  : robert
@File    : 插入排序.py

"""


def insert_sort(L):
    """
    插入排序
    时间复杂度：平均/最坏 O(n^2)，最好 O(n)
    稳定排序，原地排序
    """
    for i in range(1, len(L)):
        key = L[i]
        j = i - 1
        # 将比 key 大的元素整体向右移动一位
        while j >= 0 and L[j] > key:
            L[j + 1] = L[j]
            j -= 1
        # 在正确位置插入 key
        L[j + 1] = key
    return L


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", insert_sort(li))
