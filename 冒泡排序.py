# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:29
@Author  : robert
@File    : 冒泡排序.py

"""


def pop_sort(L):
    length = len(L)
    for i in range(1, length):
        for j in range(0, length - i):
            if L[j] > L[j + 1]:
                temp = L[j]
                L[j] = L[j + 1]
                L[j + 1] = temp
    return L


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", pop_sort(li))
