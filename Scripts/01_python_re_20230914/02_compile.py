#coding=utf-8
import re
# re.compile(pattern, flage)
#这个是提前变异，减少正则匹配的运行时间

mat = re.compile(r"\d+")

print(mat.findall("abafa 123 ddwa56"))
