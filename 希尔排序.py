# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:30
@Author  : robert
@File    : 希尔排序.py

"""


def shell_sort(arr):
    n = len(arr)
    gap = n // 2  # 初始步长，可以根据实际情况调整

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i

            # 对间隔为 gap 的元素进行插入排序
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = temp

        gap //= 2  # 缩小步长

    return arr


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", shell_sort(li))
