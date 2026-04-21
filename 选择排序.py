# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 15:45
@Author  : robert
@File    : 选择排序.py

"""


def select_sort(li):
    for i in range(len(li)):
        min = i
        for j in range(i + 1, len(li)):
            if li[min] > li[j]:
                min = j
        li[min], li[i] = li[i], li[min]
    return li


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", select_sort(li))
