# # -*- coding: utf-8 -*-
# """
# @Time    : 2023/12/21 14:07
# @Author  : robert
# @File    : 有效的括号.py
#
# 给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串，判断字符串是否有效。
# 有效字符串需满足：
#     左括号必须用相同类型的右括号闭合。
#     左括号必须以正确的顺序闭合。
#     注意空字符串可被认为是有效字符串。
# """
#
#
# # 定义一个函数is_valid，接受一个包含括号的字符串arr作为参数
# def is_valid(arr):
#     # 创建一个空栈，用于跟踪括号的匹配关系
#     stack = []
#
#     # 遍历输入的字符串中的每个字符
#     for i in arr:
#         # 如果当前字符是左括号"("，则将相应的右括号")"入栈
#         if i == "(":
#             stack.append(")")
#         # 如果当前字符是左方括号"["，则将相应的右方括号"]"入栈
#         elif i == "[":
#             stack.append("]")
#         # 如果当前字符是左花括号"{"，则将相应的右花括号"}"入栈
#         elif i == "{":
#             stack.append("}")
#         # 如果栈为空，或者栈顶元素不等于当前字符，返回False（括号不匹配）
#         elif not stack or stack[-1] != i:
#             return False
#         # 如果当前字符与栈顶元素匹配，将栈顶元素出栈
#         else:
#             stack.pop()
#
#     # 最终，如果栈为空，说明所有括号都匹配，返回True；否则返回False
#     return True if not stack else False
#
#
# # 示例：定义一个包含多个嵌套括号的字符串a
# a = "(((({{}}))))"
# # 调用is_valid函数，打印结果（True表示括号匹配，False表示不匹配）
# print(is_valid(a))
from inspect import stack


def is_valid_str(s:str,stack_dic:dict = {"(":")","[":"]","{":"}","<":">",}):

    stack_key = set(stack_dic.keys())
    stock = []
    for ch in s:
        if ch in stack_key:
            stock.append(stack_dic[ch])
        elif stock and ch !=stock.pop():
            return False
        else:
            continue
    return not stock
a = "(((({{}}))))"
# 调用is_valid函数，打印结果（True表示括号匹配，False表示不匹配）
print(is_valid_str(a))